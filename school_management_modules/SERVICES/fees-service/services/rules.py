from datetime import date

from fastapi import HTTPException
from sqlalchemy import func, select

from core import config
from models import FeeStructure, Payment, StudentFee
from services.clients import check_exists


def check_class(db, data, user):
    if data.get("class_id"):
        check_exists(config.COURSE_URL, "classes", data["class_id"], user)


def check_class_update(db, item, data, user):
    check_class(db, data, user)


def paid_total(db, fee_id: int, statuses=("success",)):
    return db.scalar(
        select(func.coalesce(func.sum(Payment.amount_paid), 0))
        .where(Payment.student_fee_id == fee_id, Payment.status.in_(statuses))
    )


def payable(amount_due, discount, fine):
    total = amount_due - discount + fine
    if total < 0:
        raise HTTPException(400, "Discount is more than the amount")
    return total


def fee_status(total, paid, due_date) -> str:
    if paid >= total:
        return "paid"
    if due_date < date.today():
        return "overdue"
    return "partial" if paid > 0 else "pending"


def new_student_fee(db, data, user):
    structure = db.get(FeeStructure, data["fee_structure_id"])
    if structure is None:
        raise HTTPException(404, "FeeStructure not found")
    check_exists(config.STUDENT_URL, "students", data["student_id"], user)
    data.setdefault("amount_due", structure.amount)
    total = payable(data["amount_due"], data.get("discount", 0), data.get("fine", 0))
    data["status"] = fee_status(total, 0, data["due_date"])


def edit_student_fee(db, item, data, user):
    db.refresh(item, with_for_update=True)  # stop payments changing it meanwhile
    total = payable(
        data.get("amount_due", item.amount_due),
        data.get("discount", item.discount),
        data.get("fine", item.fine),
    )
    if total < paid_total(db, item.id, ("success", "pending")):
        raise HTTPException(400, "New total is less than the payments already recorded")
    data["status"] = fee_status(total, paid_total(db, item.id), data.get("due_date", item.due_date))


def lock_fee(db, fee_id: int) -> StudentFee:
    """Lock the row so two payments cannot be saved at the same moment."""
    fee = db.scalar(select(StudentFee).where(StudentFee.id == fee_id).with_for_update())
    if fee is None:
        raise HTTPException(404, "StudentFee not found")
    return fee


def refresh_status(db, fee: StudentFee):
    total = payable(fee.amount_due, fee.discount, fee.fine)
    fee.status = fee_status(total, paid_total(db, fee.id), fee.due_date)


def check_balance(db, fee: StudentFee, amount):
    total = payable(fee.amount_due, fee.discount, fee.fine)
    balance = total - paid_total(db, fee.id, ("success", "pending"))
    if amount > balance:
        raise HTTPException(400, f"Amount is more than the balance of {balance}")
