from datetime import datetime
from decimal import Decimal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class GradeScaleCreate(InputSchema):
    grade: str = Field(..., max_length=5, min_length=1)
    min_percentage: Decimal = Field(..., max_digits=5, decimal_places=2, ge=0)
    max_percentage: Decimal = Field(..., max_digits=5, decimal_places=2, ge=0)
    grade_point: Decimal | None = Field(None, max_digits=4, decimal_places=2, ge=0)
    remarks: str | None = Field(None, max_length=100)


class GradeScaleUpdate(UpdateSchema):
    not_null: tuple = ("grade", "min_percentage", "max_percentage",)
    grade: str | None = Field(None, max_length=5, min_length=1)
    min_percentage: Decimal | None = Field(None, max_digits=5, decimal_places=2, ge=0)
    max_percentage: Decimal | None = Field(None, max_digits=5, decimal_places=2, ge=0)
    grade_point: Decimal | None = Field(None, max_digits=4, decimal_places=2, ge=0)
    remarks: str | None = Field(None, max_length=100)


class GradeScaleOut(OutputSchema):
    id: int
    grade: str
    min_percentage: Decimal
    max_percentage: Decimal
    grade_point: Decimal | None
    remarks: str | None
    created_at: datetime
    updated_at: datetime
