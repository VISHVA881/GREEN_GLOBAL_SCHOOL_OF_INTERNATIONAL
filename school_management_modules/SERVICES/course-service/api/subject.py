from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import subject as models
from schemas import subject as schemas

router = APIRouter(prefix="/subjects", tags=["Subjects"])
subject_crud = CRUDBase(models.Subject)


@router.post("", response_model=schemas.SubjectOut, status_code=201)
def create_subject(
    payload: schemas.SubjectCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    return subject_crud.create(db, data)


@router.get("", response_model=list[schemas.SubjectOut])
def list_subjects(
    subject_code: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return subject_crud.get_all(db, skip, limit, {"subject_code": subject_code})


@router.get("/{item_id}", response_model=schemas.SubjectOut)
def get_subject(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return subject_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.SubjectOut)
def update_subject(
    item_id: int,
    payload: schemas.SubjectUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = subject_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    return subject_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_subject(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    subject_crud.delete(db, subject_crud.get(db, item_id))
