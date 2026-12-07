from datetime import datetime
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class NotificationTemplateCreate(InputSchema):
    name: str = Field(..., max_length=100, min_length=1)
    channel: Literal['email', 'sms', 'in_app']
    subject: str | None = Field(None, max_length=200)
    body: str


class NotificationTemplateUpdate(UpdateSchema):
    not_null: tuple = ("name", "channel", "body",)
    name: str | None = Field(None, max_length=100, min_length=1)
    channel: Literal['email', 'sms', 'in_app'] | None = None
    subject: str | None = Field(None, max_length=200)
    body: str | None = None


class NotificationTemplateOut(OutputSchema):
    id: int
    name: str
    channel: str
    subject: str | None
    body: str
    created_at: datetime
    updated_at: datetime
