from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import student_fee as models
from schemas import student_fee as schemas
from services import rules
from datetime import date

from sqlalchemy import update
from core import config
from services.clients import get_my_profile

router = APIRouter(prefix="/student-fees", tags=["Student Fees"])
student_fee_crud = CRUDBase(models.StudentFee)


@router.get("/me", response_model=list[schemas.StudentFeeOut])
def my_fees(db: Session = Depends(get_db), user: dict = Depends(require_roles("student"))):
    student = get_my_profile(config.STUDENT_URL, "students", user)
    return student_fee_crud.get_all(db, 0, 500, {"student_id": student["id"]})


@router.post("/mark-overdue")
def mark_overdue(db: Session = Depends(get_db), user: dict = Depends(require_roles("admin", "accountant"))):
    result = db.execute(
        update(models.StudentFee)
        .where(models.StudentFee.due_date < date.today(),
               models.StudentFee.status.in_(["pending", "partial"]))
        .values(status="overdue")
    )
    db.commit()
    return {"updated": result.rowcount}


@router.post("", response_model=schemas.StudentFeeOut, status_code=201)
def create_student_fee(
    payload: schemas.StudentFeeCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    data = payload.model_dump(exclude_none=True)
    rules.new_student_fee(db, data, user)
    return student_fee_crud.create(db, data)


@router.get("", response_model=list[schemas.StudentFeeOut])
def list_student_fees(
    student_id: int | None = None,
    fee_structure_id: int | None = None,
    status: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    return student_fee_crud.get_all(db, skip, limit, {"student_id": student_id, "fee_structure_id": fee_structure_id, "status": status})


@router.get("/{item_id}", response_model=schemas.StudentFeeOut)
def get_student_fee(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    return student_fee_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.StudentFeeOut)
def update_student_fee(
    item_id: int,
    payload: schemas.StudentFeeUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    item = student_fee_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    rules.edit_student_fee(db, item, data, user)
    return student_fee_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_student_fee(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    student_fee_crud.delete(db, student_fee_crud.get(db, item_id))
