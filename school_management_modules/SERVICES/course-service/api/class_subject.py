from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import class_subject as models
from schemas import class_subject as schemas
from services import rules

router = APIRouter(prefix="/class-subjects", tags=["Class Subjects"])
class_subject_crud = CRUDBase(models.ClassSubject)


@router.post("", response_model=schemas.ClassSubjectOut, status_code=201)
def create_class_subject(
    payload: schemas.ClassSubjectCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.check_teacher(db, data, user)
    return class_subject_crud.create(db, data)


@router.get("", response_model=list[schemas.ClassSubjectOut])
def list_class_subjects(
    class_id: int | None = None,
    subject_id: int | None = None,
    teacher_id: int | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return class_subject_crud.get_all(db, skip, limit, {"class_id": class_id, "subject_id": subject_id, "teacher_id": teacher_id})


@router.get("/{item_id}", response_model=schemas.ClassSubjectOut)
def get_class_subject(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return class_subject_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.ClassSubjectOut)
def update_class_subject(
    item_id: int,
    payload: schemas.ClassSubjectUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = class_subject_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.check_teacher_update(db, item, data, user)
    return class_subject_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_class_subject(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    class_subject_crud.delete(db, class_subject_crud.get(db, item_id))
