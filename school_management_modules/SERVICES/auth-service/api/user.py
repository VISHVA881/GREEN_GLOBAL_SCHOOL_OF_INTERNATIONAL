from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import update
from sqlalchemy.orm import Session

from core.security import hash_password
from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import RefreshToken, Role, User
from schemas import user as schemas

router = APIRouter(prefix="/users", tags=["Users"])
user_crud = CRUDBase(User)
role_crud = CRUDBase(Role)


@router.post("", response_model=schemas.UserOut, status_code=201)
def create_user(
    payload: schemas.UserCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    role_crud.get(db, data["role_id"])
    data["password_hash"] = hash_password(data.pop("password"))
    return user_crud.create(db, data)


@router.get("/me", response_model=schemas.UserOut)
def my_account(db: Session = Depends(get_db), user: dict = Depends(require_roles())):
    return user_crud.get(db, user["id"])


@router.get("", response_model=list[schemas.UserOut])
def list_users(
    role_id: int | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return user_crud.get_all(db, skip, limit, {"role_id": role_id})


@router.get("/{item_id}", response_model=schemas.UserOut)
def get_user(item_id: int, db: Session = Depends(get_db), user: dict = Depends(require_roles("admin"))):
    return user_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.UserOut)
def update_user(
    item_id: int,
    payload: schemas.UserUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = user_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    if item_id == user["id"] and (data.get("is_active") is False or data.get("role_id", item.role_id) != item.role_id):
        raise HTTPException(400, "You cannot deactivate yourself or change your own role")
    if "role_id" in data:
        role_crud.get(db, data["role_id"])
    # Force a new login when security details change
    if {"password", "role_id", "is_active"} & data.keys():
        db.execute(update(RefreshToken).where(RefreshToken.user_id == item_id).values(is_revoked=True))
    if "password" in data:
        data["password_hash"] = hash_password(data.pop("password"))
    return user_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_user(item_id: int, db: Session = Depends(get_db), user: dict = Depends(require_roles("admin"))):
    if item_id == user["id"]:
        raise HTTPException(400, "You cannot delete yourself")
    user_crud.delete(db, user_crud.get(db, item_id))
