from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import mark as models
from schemas import mark as schemas
from services import rules

router = APIRouter(prefix="/marks", tags=["Marks"])
mark_crud = CRUDBase(models.Mark)


@router.post("", response_model=schemas.MarkOut, status_code=201)
def create_mark(
    payload: schemas.MarkCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    data = payload.model_dump(exclude_none=True)
    rules.new_mark(db, data, user)
    return mark_crud.create(db, data)


@router.get("", response_model=list[schemas.MarkOut])
def list_marks(
    exam_schedule_id: int | None = None,
    student_id: int | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    return mark_crud.get_all(db, skip, limit, {"exam_schedule_id": exam_schedule_id, "student_id": student_id})


@router.get("/{item_id}", response_model=schemas.MarkOut)
def get_mark(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    return mark_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.MarkOut)
def update_mark(
    item_id: int,
    payload: schemas.MarkUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    item = mark_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.edit_mark(db, item, data, user)
    return mark_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_mark(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    mark_crud.delete(db, mark_crud.get(db, item_id))
