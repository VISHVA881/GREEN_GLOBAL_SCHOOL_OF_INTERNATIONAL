import uuid
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import payment as models
from schemas import payment as schemas
from services import rules

router = APIRouter(prefix="/payments", tags=["Payments"])
payment_crud = CRUDBase(models.Payment)

# Which status changes are allowed. Payments are never edited or deleted.
ALLOWED = {"pending": ["success", "failed"], "success": ["refunded"]}


@router.post("", response_model=schemas.PaymentOut, status_code=201)
def create_payment(
    payload: schemas.PaymentCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    data = payload.model_dump(exclude_none=True)
    if data.get("status", "success") not in ("success", "pending"):
        raise HTTPException(400, "A new payment must be success or pending")
    fee = rules.lock_fee(db, data["student_fee_id"])
    rules.check_balance(db, fee, data["amount_paid"])
    data["receipt_no"] = f"RCP-{uuid.uuid4().hex[:16].upper()}"
    data["received_by"] = user["id"]
    payment = models.Payment(**data)
    db.add(payment)
    db.flush()
    rules.refresh_status(db, fee)
    db.commit()
    db.refresh(payment)
    return payment


@router.get("", response_model=list[schemas.PaymentOut])
def list_payments(
    student_fee_id: int | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    return payment_crud.get_all(db, skip, limit, {"student_fee_id": student_fee_id})


@router.get("/{item_id}", response_model=schemas.PaymentOut)
def get_payment(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    return payment_crud.get(db, item_id)


@router.patch("/{item_id}/status", response_model=schemas.PaymentOut)
def change_status(
    item_id: int,
    status: Literal["success", "failed", "refunded"],
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "accountant")),
):
    payment = payment_crud.get(db, item_id)
    fee = rules.lock_fee(db, payment.student_fee_id)
    db.refresh(payment, with_for_update=True)
    if status not in ALLOWED.get(payment.status, []):
        raise HTTPException(400, f"Cannot change {payment.status} to {status}")
    payment.status = status
    db.flush()
    rules.refresh_status(db, fee)
    db.commit()
    db.refresh(payment)
    return payment
