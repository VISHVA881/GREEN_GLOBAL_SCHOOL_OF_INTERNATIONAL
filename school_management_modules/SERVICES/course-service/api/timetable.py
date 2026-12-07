from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import timetable as models
from schemas import timetable as schemas
from services import rules

router = APIRouter(prefix="/timetables", tags=["Timetables"])
timetable_crud = CRUDBase(models.Timetable)


@router.post("", response_model=schemas.TimetableOut, status_code=201)
def create_timetable(
    payload: schemas.TimetableCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.check_times(db, data, user)
    return timetable_crud.create(db, data)


@router.get("", response_model=list[schemas.TimetableOut])
def list_timetables(
    class_subject_id: int | None = None,
    day_of_week: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return timetable_crud.get_all(db, skip, limit, {"class_subject_id": class_subject_id, "day_of_week": day_of_week})


@router.get("/{item_id}", response_model=schemas.TimetableOut)
def get_timetable(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return timetable_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.TimetableOut)
def update_timetable(
    item_id: int,
    payload: schemas.TimetableUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = timetable_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.check_times_update(db, item, data, user)
    return timetable_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_timetable(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    timetable_crud.delete(db, timetable_crud.get(db, item_id))
