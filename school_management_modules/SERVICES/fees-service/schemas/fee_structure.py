from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class FeeStructureCreate(InputSchema):
    class_id: int = Field(..., gt=0)
    academic_year: str = Field(..., pattern=r"^\d{4}-\d{2}$")
    fee_type: str = Field(..., max_length=50, min_length=1)
    amount: Decimal = Field(..., max_digits=10, decimal_places=2, ge=0)
    frequency: Literal['monthly', 'quarterly', 'yearly', 'one_time']


class FeeStructureUpdate(UpdateSchema):
    not_null: tuple = ("class_id", "academic_year", "fee_type", "amount", "frequency",)
    class_id: int | None = Field(None, gt=0)
    academic_year: str | None = Field(None, pattern=r"^\d{4}-\d{2}$")
    fee_type: str | None = Field(None, max_length=50, min_length=1)
    amount: Decimal | None = Field(None, max_digits=10, decimal_places=2, ge=0)
    frequency: Literal['monthly', 'quarterly', 'yearly', 'one_time'] | None = None


class FeeStructureOut(OutputSchema):
    id: int
    class_id: int
    academic_year: str
    fee_type: str
    amount: Decimal
    frequency: str
    created_at: datetime
    updated_at: datetime
