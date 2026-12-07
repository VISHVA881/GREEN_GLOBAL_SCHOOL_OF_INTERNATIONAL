from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import enrollment as models
from schemas import enrollment as schemas
from services import rules

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])
enrollment_crud = CRUDBase(models.Enrollment)


@router.post("", response_model=schemas.EnrollmentOut, status_code=201)
def create_enrollment(
    payload: schemas.EnrollmentCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    rules.check_class(db, data, user)
    return enrollment_crud.create(db, data)


@router.get("", response_model=list[schemas.EnrollmentOut])
def list_enrollments(
    student_id: int | None = None,
    class_id: int | None = None,
    academic_year: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher", "accountant")),
):
    return enrollment_crud.get_all(db, skip, limit, {"student_id": student_id, "class_id": class_id, "academic_year": academic_year})


@router.get("/{item_id}", response_model=schemas.EnrollmentOut)
def get_enrollment(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher", "accountant")),
):
    return enrollment_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.EnrollmentOut)
def update_enrollment(
    item_id: int,
    payload: schemas.EnrollmentUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = enrollment_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.check_class_update(db, item, data, user)
    return enrollment_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_enrollment(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    enrollment_crud.delete(db, enrollment_crud.get(db, item_id))
