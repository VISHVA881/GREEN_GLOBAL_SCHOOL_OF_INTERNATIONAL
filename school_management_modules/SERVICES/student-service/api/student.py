from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import student as models
from schemas import student as schemas
from services import rules
from fastapi import HTTPException
from sqlalchemy import select

router = APIRouter(prefix="/students", tags=["Students"])
student_crud = CRUDBase(models.Student)


@router.get("/me", response_model=schemas.StudentOut)
def my_profile(db: Session = Depends(get_db), user: dict = Depends(require_roles("student"))):
    item = db.scalar(select(models.Student).where(models.Student.user_id == user["id"]))
    if item is None:
        raise HTTPException(404, "No student profile is linked to your login")
    return item


@router.post("", response_model=schemas.StudentOut, status_code=201)
def create_student(
    payload: schemas.StudentCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.check_user(db, data, user)
    return student_crud.create(db, data)


@router.get("", response_model=list[schemas.StudentOut])
def list_students(
    status: str | None = None,
    admission_no: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher", "accountant")),
):
    return student_crud.get_all(db, skip, limit, {"status": status, "admission_no": admission_no})


@router.get("/{item_id}", response_model=schemas.StudentOut)
def get_student(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher", "accountant")),
):
    return student_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.StudentOut)
def update_student(
    item_id: int,
    payload: schemas.StudentUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = student_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.check_user_update(db, item, data, user)
    return student_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_student(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    student_crud.delete(db, student_crud.get(db, item_id))
