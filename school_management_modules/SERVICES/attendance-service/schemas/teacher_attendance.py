from datetime import date, datetime, time
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class TeacherAttendanceCreate(InputSchema):
    teacher_id: int = Field(..., gt=0)
    attendance_date: date
    status: Literal['present', 'absent', 'late', 'leave']
    check_in: time | None = None
    check_out: time | None = None
    remarks: str | None = Field(None, max_length=255)


class TeacherAttendanceUpdate(UpdateSchema):
    not_null: tuple = ("status",)
    status: Literal['present', 'absent', 'late', 'leave'] | None = None
    check_in: time | None = None
    check_out: time | None = None
    remarks: str | None = Field(None, max_length=255)


class TeacherAttendanceOut(OutputSchema):
    id: int
    teacher_id: int
    attendance_date: date
    status: str
    check_in: time | None
    check_out: time | None
    remarks: str | None
    created_at: datetime
    updated_at: datetime
