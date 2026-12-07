from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import exam as models
from schemas import exam as schemas
from services import rules

router = APIRouter(prefix="/exams", tags=["Exams"])
exam_crud = CRUDBase(models.Exam)


@router.post("", response_model=schemas.ExamOut, status_code=201)
def create_exam(
    payload: schemas.ExamCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.check_exam_dates(db, data, user)
    return exam_crud.create(db, data)


@router.get("", response_model=list[schemas.ExamOut])
def list_exams(
    academic_year: str | None = None,
    status: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return exam_crud.get_all(db, skip, limit, {"academic_year": academic_year, "status": status})


@router.get("/{item_id}", response_model=schemas.ExamOut)
def get_exam(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return exam_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.ExamOut)
def update_exam(
    item_id: int,
    payload: schemas.ExamUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = exam_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.check_exam_dates_update(db, item, data, user)
    return exam_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_exam(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    exam_crud.delete(db, exam_crud.get(db, item_id))
