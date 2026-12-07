from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import role as models
from schemas import role as schemas

router = APIRouter(prefix="/roles", tags=["Roles"])
role_crud = CRUDBase(models.Role)


@router.get("", response_model=list[schemas.RoleOut])
def list_roles(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return role_crud.get_all(db, skip, limit, {})


@router.get("/{item_id}", response_model=schemas.RoleOut)
def get_role(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return role_crud.get(db, item_id)
