from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

from schemas.base import InputSchema


class SendNotification(InputSchema):
    title: str = Field(..., min_length=1, max_length=200)
    message: str = Field(..., min_length=1)
    channel: Literal["email", "sms", "in_app"]
    template_id: int | None = None
    user_ids: list[int] = Field(..., min_length=1, max_length=200)


class MyNotification(BaseModel):
    id: int
    title: str
    message: str
    sent_at: datetime | None
    read_at: datetime | None
