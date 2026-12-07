from datetime import datetime
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class NotificationCreate(InputSchema):
    template_id: int | None = Field(None, gt=0)
    title: str = Field(..., max_length=200, min_length=1)
    message: str
    channel: Literal['email', 'sms', 'in_app']


class NotificationUpdate(UpdateSchema):
    not_null: tuple = ("title", "message", "channel",)
    template_id: int | None = Field(None, gt=0)
    title: str | None = Field(None, max_length=200, min_length=1)
    message: str | None = None
    channel: Literal['email', 'sms', 'in_app'] | None = None


class NotificationOut(OutputSchema):
    id: int
    template_id: int | None
    title: str
    message: str
    channel: str
    created_by: int
    created_at: datetime
    updated_at: datetime
