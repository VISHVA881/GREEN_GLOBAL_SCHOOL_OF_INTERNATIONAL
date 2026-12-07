from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import teacher_qualification as models
from schemas import teacher_qualification as schemas

router = APIRouter(prefix="/teacher-qualifications", tags=["Teacher Qualifications"])
teacher_qualification_crud = CRUDBase(models.TeacherQualification)


@router.post("", response_model=schemas.TeacherQualificationOut, status_code=201)
def create_teacher_qualification(
    payload: schemas.TeacherQualificationCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    return teacher_qualification_crud.create(db, data)


@router.get("", response_model=list[schemas.TeacherQualificationOut])
def list_teacher_qualifications(
    teacher_id: int | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    return teacher_qualification_crud.get_all(db, skip, limit, {"teacher_id": teacher_id})


@router.get("/{item_id}", response_model=schemas.TeacherQualificationOut)
def get_teacher_qualification(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    return teacher_qualification_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.TeacherQualificationOut)
def update_teacher_qualification(
    item_id: int,
    payload: schemas.TeacherQualificationUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = teacher_qualification_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    return teacher_qualification_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_teacher_qualification(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    teacher_qualification_crud.delete(db, teacher_qualification_crud.get(db, item_id))
