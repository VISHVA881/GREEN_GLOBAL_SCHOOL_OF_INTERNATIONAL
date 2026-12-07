from datetime import datetime

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class RoleCreate(InputSchema):
    name: str = Field(..., max_length=30, min_length=1)
    description: str | None = Field(None, max_length=200)


class RoleUpdate(UpdateSchema):
    not_null: tuple = ("name",)
    name: str | None = Field(None, max_length=30, min_length=1)
    description: str | None = Field(None, max_length=200)


class RoleOut(OutputSchema):
    id: int
    name: str
    description: str | None
    created_at: datetime
    updated_at: datetime
