from datetime import date, datetime

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class LeaveRequestCreate(InputSchema):
    from_date: date
    to_date: date
    reason: str = Field(..., max_length=255, min_length=1)


class LeaveRequestUpdate(UpdateSchema):
    not_null: tuple = ("from_date", "to_date", "reason",)
    from_date: date | None = None
    to_date: date | None = None
    reason: str | None = Field(None, max_length=255, min_length=1)


class LeaveRequestOut(OutputSchema):
    id: int
    user_id: int
    from_date: date
    to_date: date
    reason: str
    status: str
    approved_by: int | None
    approved_at: datetime | None
    created_at: datetime
    updated_at: datetime
