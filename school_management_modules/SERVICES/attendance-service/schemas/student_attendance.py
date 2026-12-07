from datetime import date, datetime
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class StudentAttendanceCreate(InputSchema):
    student_id: int = Field(..., gt=0)
    class_id: int = Field(..., gt=0)
    attendance_date: date
    status: Literal['present', 'absent', 'late', 'leave']
    marked_by: str | None = Field(None, max_length=100)
    remarks: str | None = Field(None, max_length=255)


class StudentAttendanceUpdate(UpdateSchema):
    not_null: tuple = ("status",)
    status: Literal['present', 'absent', 'late', 'leave'] | None = None
    remarks: str | None = Field(None, max_length=255)


class StudentAttendanceOut(OutputSchema):
    id: int
    student_id: int
    class_id: int
    attendance_date: date
    status: str
    marked_by: str | None
    remarks: str | None
    created_at: datetime
    updated_at: datetime
