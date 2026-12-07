from datetime import datetime
from decimal import Decimal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class MarkCreate(InputSchema):
    exam_schedule_id: int = Field(..., gt=0)
    student_id: int = Field(..., gt=0)
    marks_obtained: Decimal | None = Field(None, max_digits=5, decimal_places=2, ge=0)
    is_absent: bool | None = None
    remarks: str | None = Field(None, max_length=255)
    entered_by: int | None = None


class MarkUpdate(UpdateSchema):
    not_null: tuple = ("is_absent",)
    marks_obtained: Decimal | None = Field(None, max_digits=5, decimal_places=2, ge=0)
    is_absent: bool | None = None
    remarks: str | None = Field(None, max_length=255)


class MarkOut(OutputSchema):
    id: int
    exam_schedule_id: int
    student_id: int
    marks_obtained: Decimal | None
    is_absent: bool
    remarks: str | None
    entered_by: int
    created_at: datetime
    updated_at: datetime
