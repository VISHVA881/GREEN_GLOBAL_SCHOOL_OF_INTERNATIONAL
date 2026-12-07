from datetime import datetime, time
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class TimetableCreate(InputSchema):
    class_subject_id: int = Field(..., gt=0)
    day_of_week: Literal['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
    period_no: int = Field(..., gt=0)
    start_time: time
    end_time: time


class TimetableUpdate(UpdateSchema):
    not_null: tuple = ("class_subject_id", "day_of_week", "period_no", "start_time", "end_time",)
    class_subject_id: int | None = Field(None, gt=0)
    day_of_week: Literal['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday'] | None = None
    period_no: int | None = Field(None, gt=0)
    start_time: time | None = None
    end_time: time | None = None


class TimetableOut(OutputSchema):
    id: int
    class_subject_id: int
    day_of_week: str
    period_no: int
    start_time: time
    end_time: time
    created_at: datetime
    updated_at: datetime
