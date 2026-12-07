from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import fee_structure as models
from schemas import fee_structure as schemas
from services import rules

router = APIRouter(prefix="/fee-structures", tags=["Fee Structures"])
fee_structure_crud = CRUDBase(models.FeeStructure)


@router.post("", response_model=schemas.FeeStructureOut, status_code=201)
def create_fee_structure(
    payload: schemas.FeeStructureCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    data = payload.model_dump(exclude_none=True)
    rules.check_class(db, data, user)
    return fee_structure_crud.create(db, data)


@router.get("", response_model=list[schemas.FeeStructureOut])
def list_fee_structures(
    class_id: int | None = None,
    academic_year: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    return fee_structure_crud.get_all(db, skip, limit, {"class_id": class_id, "academic_year": academic_year})


@router.get("/{item_id}", response_model=schemas.FeeStructureOut)
def get_fee_structure(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    return fee_structure_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.FeeStructureOut)
def update_fee_structure(
    item_id: int,
    payload: schemas.FeeStructureUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    item = fee_structure_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.check_class_update(db, item, data, user)
    return fee_structure_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_fee_structure(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    fee_structure_crud.delete(db, fee_structure_crud.get(db, item_id))
