from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import guardian as models
from schemas import guardian as schemas

router = APIRouter(prefix="/guardians", tags=["Guardians"])
guardian_crud = CRUDBase(models.Guardian)


@router.post("", response_model=schemas.GuardianOut, status_code=201)
def create_guardian(
    payload: schemas.GuardianCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    return guardian_crud.create(db, data)


@router.get("", response_model=list[schemas.GuardianOut])
def list_guardians(
    student_id: int | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher", "accountant")),
):
    return guardian_crud.get_all(db, skip, limit, {"student_id": student_id})


@router.get("/{item_id}", response_model=schemas.GuardianOut)
def get_guardian(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher", "accountant")),
):
    return guardian_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.GuardianOut)
def update_guardian(
    item_id: int,
    payload: schemas.GuardianUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = guardian_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    return guardian_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_guardian(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    guardian_crud.delete(db, guardian_crud.get(db, item_id))
