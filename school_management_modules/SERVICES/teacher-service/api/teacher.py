from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import teacher as models
from schemas import teacher as schemas
from services import rules
from fastapi import HTTPException
from sqlalchemy import select

router = APIRouter(prefix="/teachers", tags=["Teachers"])
teacher_crud = CRUDBase(models.Teacher)


@router.get("/me", response_model=schemas.TeacherOut)
def my_profile(db: Session = Depends(get_db), user: dict = Depends(require_roles("teacher"))):
    item = db.scalar(select(models.Teacher).where(models.Teacher.user_id == user["id"]))
    if item is None:
        raise HTTPException(404, "No teacher profile is linked to your login")
    return item


@router.post("", response_model=schemas.TeacherOut, status_code=201)
def create_teacher(
    payload: schemas.TeacherCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.check_user(db, data, user)
    return teacher_crud.create(db, data)


@router.get("", response_model=list[schemas.TeacherOut])
def list_teachers(
    status: str | None = None,
    employee_no: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher", "accountant")),
):
    return teacher_crud.get_all(db, skip, limit, {"status": status, "employee_no": employee_no})


@router.get("/{item_id}", response_model=schemas.TeacherOut)
def get_teacher(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher", "accountant")),
):
    return teacher_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.TeacherOut)
def update_teacher(
    item_id: int,
    payload: schemas.TeacherUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = teacher_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.check_user_update(db, item, data, user)
    return teacher_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_teacher(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    teacher_crud.delete(db, teacher_crud.get(db, item_id))
