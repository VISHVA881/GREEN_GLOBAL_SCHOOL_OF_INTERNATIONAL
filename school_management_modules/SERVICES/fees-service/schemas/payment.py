from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class PaymentCreate(InputSchema):
    student_fee_id: int = Field(..., gt=0)
    amount_paid: Decimal = Field(..., max_digits=10, decimal_places=2, gt=0)
    payment_mode: Literal['cash', 'card', 'upi', 'bank_transfer', 'cheque']
    transaction_ref: str | None = Field(None, max_length=100)
    status: Literal['success', 'pending', 'failed', 'refunded'] | None = None


class PaymentUpdate(UpdateSchema):
    not_null: tuple = ("student_fee_id", "amount_paid", "payment_mode", "status",)
    student_fee_id: int | None = Field(None, gt=0)
    amount_paid: Decimal | None = Field(None, max_digits=10, decimal_places=2, gt=0)
    payment_mode: Literal['cash', 'card', 'upi', 'bank_transfer', 'cheque'] | None = None
    transaction_ref: str | None = Field(None, max_length=100)
    status: Literal['success', 'pending', 'failed', 'refunded'] | None = None


class PaymentOut(OutputSchema):
    id: int
    student_fee_id: int
    receipt_no: str
    amount_paid: Decimal
    payment_date: datetime
    payment_mode: str
    transaction_ref: str | None
    status: str
    received_by: int | None
    created_at: datetime
    updated_at: datetime
