from datetime import date, datetime
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class ExamCreate(InputSchema):
    exam_name: str = Field(..., max_length=100, min_length=1)
    exam_type: str = Field(..., max_length=30, min_length=1)
    academic_year: str = Field(..., pattern=r"^\d{4}-\d{2}$")
    start_date: date | None = None
    end_date: date | None = None
    status: Literal['scheduled', 'ongoing', 'completed', 'published'] | None = None


class ExamUpdate(UpdateSchema):
    not_null: tuple = ("exam_name", "exam_type", "academic_year", "status",)
    exam_name: str | None = Field(None, max_length=100, min_length=1)
    exam_type: str | None = Field(None, max_length=30, min_length=1)
    academic_year: str | None = Field(None, pattern=r"^\d{4}-\d{2}$")
    start_date: date | None = None
    end_date: date | None = None
    status: Literal['scheduled', 'ongoing', 'completed', 'published'] | None = None


class ExamOut(OutputSchema):
    id: int
    exam_name: str
    exam_type: str
    academic_year: str
    start_date: date | None
    end_date: date | None
    status: str
    created_at: datetime
    updated_at: datetime
