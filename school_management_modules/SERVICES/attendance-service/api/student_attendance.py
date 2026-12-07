from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import student_attendance as models
from schemas import student_attendance as schemas
from services import rules
from sqlalchemy import func, select
from core import config
from services.clients import get_my_profile

router = APIRouter(prefix="/student-attendance", tags=["Student Attendance"])
student_attendance_crud = CRUDBase(models.StudentAttendance)


@router.post("/bulk", response_model=list[schemas.StudentAttendanceOut], status_code=201)
def mark_class(
    payload: list[schemas.StudentAttendanceCreate],
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    """Mark many students at once. Either all rows are saved or none."""
    items = []
    for row in payload:
        data = row.model_dump(exclude_none=True)
        rules.new_student_attendance(db, data, user)
        items.append(models.StudentAttendance(**data))
    db.add_all(items)
    db.commit()
    for item in items:
        db.refresh(item)
    return items


@router.get("/me", response_model=list[schemas.StudentAttendanceOut])
def my_attendance(db: Session = Depends(get_db), user: dict = Depends(require_roles("student"))):
    student = get_my_profile(config.STUDENT_URL, "students", user)
    return student_attendance_crud.get_all(db, 0, 500, {"student_id": student["id"]})


@router.get("/summary/{student_id}")
def attendance_summary(
    student_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    column = models.StudentAttendance.status
    rows = db.execute(
        select(column, func.count())
        .where(models.StudentAttendance.student_id == student_id)
        .group_by(column)
    ).all()
    counts = {status: count for status, count in rows}
    total = sum(counts.values())
    attended = counts.get("present", 0) + counts.get("late", 0)
    percentage = round(attended * 100 / total, 2) if total else 0
    return {"student_id": student_id, "total_days": total, "counts": counts, "percentage": percentage}


@router.post("", response_model=schemas.StudentAttendanceOut, status_code=201)
def create_student_attendance(
    payload: schemas.StudentAttendanceCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    data = payload.model_dump(exclude_none=True)
    rules.new_student_attendance(db, data, user)
    return student_attendance_crud.create(db, data)


@router.get("", response_model=list[schemas.StudentAttendanceOut])
def list_student_attendance(
    student_id: int | None = None,
    class_id: int | None = None,
    attendance_date: date | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    return student_attendance_crud.get_all(db, skip, limit, {"student_id": student_id, "class_id": class_id, "attendance_date": attendance_date})


@router.get("/{item_id}", response_model=schemas.StudentAttendanceOut)
def get_student_attendance(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    return student_attendance_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.StudentAttendanceOut)
def update_student_attendance(
    item_id: int,
    payload: schemas.StudentAttendanceUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    item = student_attendance_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    return student_attendance_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_student_attendance(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    student_attendance_crud.delete(db, student_attendance_crud.get(db, item_id))
