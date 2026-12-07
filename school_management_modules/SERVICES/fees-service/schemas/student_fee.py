from datetime import date, datetime
from decimal import Decimal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class StudentFeeCreate(InputSchema):
    student_id: int = Field(..., gt=0)
    fee_structure_id: int = Field(..., gt=0)
    amount_due: Decimal | None = Field(None, max_digits=10, decimal_places=2, ge=0)
    discount: Decimal | None = Field(None, max_digits=10, decimal_places=2, ge=0)
    fine: Decimal | None = Field(None, max_digits=10, decimal_places=2, ge=0)
    due_date: date


class StudentFeeUpdate(UpdateSchema):
    not_null: tuple = ("amount_due", "discount", "fine", "due_date",)
    amount_due: Decimal | None = Field(None, max_digits=10, decimal_places=2, ge=0)
    discount: Decimal | None = Field(None, max_digits=10, decimal_places=2, ge=0)
    fine: Decimal | None = Field(None, max_digits=10, decimal_places=2, ge=0)
    due_date: date | None = None


class StudentFeeOut(OutputSchema):
    id: int
    student_id: int
    fee_structure_id: int
    amount_due: Decimal
    discount: Decimal
    fine: Decimal
    due_date: date
    status: str
    created_at: datetime
    updated_at: datetime
