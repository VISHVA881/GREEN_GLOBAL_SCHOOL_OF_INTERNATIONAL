from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import grade_scale as models
from schemas import grade_scale as schemas
from services import rules

router = APIRouter(prefix="/grade-scales", tags=["Grade Scales"])
grade_scale_crud = CRUDBase(models.GradeScale)


@router.post("", response_model=schemas.GradeScaleOut, status_code=201)
def create_grade_scale(
    payload: schemas.GradeScaleCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.check_scale(db, data, user)
    return grade_scale_crud.create(db, data)


@router.get("", response_model=list[schemas.GradeScaleOut])
def list_grade_scales(
    grade: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return grade_scale_crud.get_all(db, skip, limit, {"grade": grade})


@router.get("/{item_id}", response_model=schemas.GradeScaleOut)
def get_grade_scale(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    return grade_scale_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.GradeScaleOut)
def update_grade_scale(
    item_id: int,
    payload: schemas.GradeScaleUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = grade_scale_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.check_scale_update(db, item, data, user)
    return grade_scale_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_grade_scale(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    grade_scale_crud.delete(db, grade_scale_crud.get(db, item_id))
