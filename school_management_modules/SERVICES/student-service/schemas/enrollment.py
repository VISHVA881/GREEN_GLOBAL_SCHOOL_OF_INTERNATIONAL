from datetime import datetime
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class EnrollmentCreate(InputSchema):
    student_id: int = Field(..., gt=0)
    class_id: int = Field(..., gt=0)
    academic_year: str = Field(..., pattern=r"^\d{4}-\d{2}$")
    roll_no: int | None = Field(None, gt=0)
    status: Literal['active', 'completed', 'withdrawn'] | None = None


class EnrollmentUpdate(UpdateSchema):
    not_null: tuple = ("class_id", "academic_year", "status",)
    class_id: int | None = Field(None, gt=0)
    academic_year: str | None = Field(None, pattern=r"^\d{4}-\d{2}$")
    roll_no: int | None = Field(None, gt=0)
    status: Literal['active', 'completed', 'withdrawn'] | None = None


class EnrollmentOut(OutputSchema):
    id: int
    student_id: int
    class_id: int
    academic_year: str
    roll_no: int | None
    status: str
    created_at: datetime
    updated_at: datetime
