from datetime import datetime

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class RefreshTokenCreate(InputSchema):
    user_id: int = Field(..., gt=0)
    token_hash: str = Field(..., max_length=255, min_length=1)
    expires_at: datetime
    is_revoked: bool | None = None


class RefreshTokenUpdate(UpdateSchema):
    not_null: tuple = ("user_id", "token_hash", "expires_at", "is_revoked",)
    user_id: int | None = Field(None, gt=0)
    token_hash: str | None = Field(None, max_length=255, min_length=1)
    expires_at: datetime | None = None
    is_revoked: bool | None = None


class RefreshTokenOut(OutputSchema):
    id: int
    user_id: int
    token_hash: str
    expires_at: datetime
    is_revoked: bool
    created_at: datetime
    updated_at: datetime
