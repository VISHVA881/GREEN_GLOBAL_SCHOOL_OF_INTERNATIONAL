from datetime import date, datetime, time
from decimal import Decimal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class ExamScheduleCreate(InputSchema):
    exam_id: int = Field(..., gt=0)
    class_id: int = Field(..., gt=0)
    subject_id: int = Field(..., gt=0)
    exam_date: date
    start_time: time | None = None
    end_time: time | None = None
    max_marks: Decimal = Field(..., max_digits=5, decimal_places=2, ge=0)
    pass_marks: Decimal = Field(..., max_digits=5, decimal_places=2, ge=0)


class ExamScheduleUpdate(UpdateSchema):
    not_null: tuple = ("class_id", "subject_id", "exam_date", "max_marks", "pass_marks",)
    class_id: int | None = Field(None, gt=0)
    subject_id: int | None = Field(None, gt=0)
    exam_date: date | None = None
    start_time: time | None = None
    end_time: time | None = None
    max_marks: Decimal | None = Field(None, max_digits=5, decimal_places=2, ge=0)
    pass_marks: Decimal | None = Field(None, max_digits=5, decimal_places=2, ge=0)


class ExamScheduleOut(OutputSchema):
    id: int
    exam_id: int
    class_id: int
    subject_id: int
    exam_date: date
    start_time: time | None
    end_time: time | None
    max_marks: Decimal
    pass_marks: Decimal
    created_at: datetime
    updated_at: datetime
