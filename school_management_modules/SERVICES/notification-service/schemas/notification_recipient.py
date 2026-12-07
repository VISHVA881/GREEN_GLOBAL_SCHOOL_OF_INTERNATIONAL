from datetime import datetime
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class NotificationRecipientCreate(InputSchema):
    notification_id: int = Field(..., gt=0)
    user_id: int = Field(..., gt=0)
    delivery_status: Literal['pending', 'sent', 'failed'] | None = None
    sent_at: datetime | None = None
    read_at: datetime | None = None
    error_message: str | None = Field(None, max_length=255)


class NotificationRecipientUpdate(UpdateSchema):
    not_null: tuple = ("notification_id", "user_id", "delivery_status",)
    notification_id: int | None = Field(None, gt=0)
    user_id: int | None = Field(None, gt=0)
    delivery_status: Literal['pending', 'sent', 'failed'] | None = None
    sent_at: datetime | None = None
    read_at: datetime | None = None
    error_message: str | None = Field(None, max_length=255)


class NotificationRecipientOut(OutputSchema):
    id: int
    notification_id: int
    user_id: int
    delivery_status: str
    sent_at: datetime | None
    read_at: datetime | None
    error_message: str | None
    created_at: datetime
    updated_at: datetime
