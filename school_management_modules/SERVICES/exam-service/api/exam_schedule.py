from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import exam_schedule as models
from schemas import exam_schedule as schemas
from services import rules

router = APIRouter(prefix="/exam-schedules", tags=["Exam Schedules"])
exam_schedule_crud = CRUDBase(models.ExamSchedule)


@router.post("", response_model=schemas.ExamScheduleOut, status_code=201)
def create_exam_schedule(
    payload: schemas.ExamScheduleCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.new_schedule(db, data, user)
    return exam_schedule_crud.create(db, data)


@router.get("", response_model=list[schemas.ExamScheduleOut])
def list_exam_schedules(
    exam_id: int | None = None,
    class_id: int | None = None,
    subject_id: int | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return exam_schedule_crud.get_all(db, skip, limit, {"exam_id": exam_id, "class_id": class_id, "subject_id": subject_id})


@router.get("/{item_id}", response_model=schemas.ExamScheduleOut)
def get_exam_schedule(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return exam_schedule_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.ExamScheduleOut)
def update_exam_schedule(
    item_id: int,
    payload: schemas.ExamScheduleUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = exam_schedule_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.edit_schedule(db, item, data, user)
    return exam_schedule_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_exam_schedule(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    exam_schedule_crud.delete(db, exam_schedule_crud.get(db, item_id))
