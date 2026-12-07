from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import school_class as models
from schemas import school_class as schemas
from services import rules

router = APIRouter(prefix="/classes", tags=["Classes"])
school_class_crud = CRUDBase(models.SchoolClass)


@router.post("", response_model=schemas.SchoolClassOut, status_code=201)
def create_school_class(
    payload: schemas.SchoolClassCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.check_class_teacher(db, data, user)
    return school_class_crud.create(db, data)


@router.get("", response_model=list[schemas.SchoolClassOut])
def list_classes(
    academic_year: str | None = None,
    class_teacher_id: int | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return school_class_crud.get_all(db, skip, limit, {"academic_year": academic_year, "class_teacher_id": class_teacher_id})


@router.get("/{item_id}", response_model=schemas.SchoolClassOut)
def get_school_class(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return school_class_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.SchoolClassOut)
def update_school_class(
    item_id: int,
    payload: schemas.SchoolClassUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = school_class_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.check_class_teacher_update(db, item, data, user)
    return school_class_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_school_class(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    school_class_crud.delete(db, school_class_crud.get(db, item_id))
