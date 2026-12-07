from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import teacher_attendance as models
from schemas import teacher_attendance as schemas
from services import rules
from core import config
from services.clients import get_my_profile

router = APIRouter(prefix="/teacher-attendance", tags=["Teacher Attendance"])
teacher_attendance_crud = CRUDBase(models.TeacherAttendance)


@router.get("/me", response_model=list[schemas.TeacherAttendanceOut])
def my_attendance(db: Session = Depends(get_db), user: dict = Depends(require_roles("teacher"))):
    teacher = get_my_profile(config.TEACHER_URL, "teachers", user)
    return teacher_attendance_crud.get_all(db, 0, 500, {"teacher_id": teacher["id"]})


@router.post("", response_model=schemas.TeacherAttendanceOut, status_code=201)
def create_teacher_attendance(
    payload: schemas.TeacherAttendanceCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.new_teacher_attendance(db, data, user)
    return teacher_attendance_crud.create(db, data)


@router.get("", response_model=list[schemas.TeacherAttendanceOut])
def list_teacher_attendance(
    teacher_id: int | None = None,
    attendance_date: date | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return teacher_attendance_crud.get_all(db, skip, limit, {"teacher_id": teacher_id, "attendance_date": attendance_date})


@router.get("/{item_id}", response_model=schemas.TeacherAttendanceOut)
def get_teacher_attendance(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return teacher_attendance_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.TeacherAttendanceOut)
def update_teacher_attendance(
    item_id: int,
    payload: schemas.TeacherAttendanceUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = teacher_attendance_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    return teacher_attendance_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_teacher_attendance(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    teacher_attendance_crud.delete(db, teacher_attendance_crud.get(db, item_id))
