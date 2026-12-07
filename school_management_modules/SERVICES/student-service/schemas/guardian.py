from datetime import datetime

from pydantic import EmailStr, Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class GuardianCreate(InputSchema):
    student_id: int = Field(..., gt=0)
    name: str = Field(..., max_length=100, min_length=1)
    relationship: str = Field(..., max_length=30, min_length=1)
    phone: str = Field(..., max_length=15, min_length=1)
    email: EmailStr | None = Field(None, max_length=100)
    occupation: str | None = Field(None, max_length=100)
    address: str | None = Field(None, max_length=255)
    is_primary: bool | None = None


class GuardianUpdate(UpdateSchema):
    not_null: tuple = ("name", "relationship", "phone", "is_primary",)
    name: str | None = Field(None, max_length=100, min_length=1)
    relationship: str | None = Field(None, max_length=30, min_length=1)
    phone: str | None = Field(None, max_length=15, min_length=1)
    email: EmailStr | None = Field(None, max_length=100)
    occupation: str | None = Field(None, max_length=100)
    address: str | None = Field(None, max_length=255)
    is_primary: bool | None = None


class GuardianOut(OutputSchema):
    id: int
    student_id: int
    name: str
    relationship: str
    phone: str
    email: str | None
    occupation: str | None
    address: str | None
    is_primary: bool
    created_at: datetime
    updated_at: datetime
