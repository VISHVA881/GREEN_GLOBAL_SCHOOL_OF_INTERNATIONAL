from datetime import datetime

from pydantic import EmailStr, Field, field_validator

from schemas.base import InputSchema, OutputSchema, UpdateSchema


def check_length(password: str | None):
    if password and len(password.encode()) > 72:
        raise ValueError("Password is too long")
    return password


class UserCreate(InputSchema):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr = Field(..., max_length=100)
    phone: str | None = Field(None, max_length=15)
    password: str = Field(..., min_length=8)
    role_id: int = Field(..., gt=0)

    _password = field_validator("password")(check_length)


class UserUpdate(UpdateSchema):
    not_null: tuple = ("username", "email", "password", "role_id", "is_active")
    username: str | None = Field(None, min_length=3, max_length=50)
    email: EmailStr | None = Field(None, max_length=100)
    phone: str | None = Field(None, max_length=15)
    password: str | None = Field(None, min_length=8)
    role_id: int | None = Field(None, gt=0)
    is_active: bool | None = None

    _password = field_validator("password")(check_length)


class UserOut(OutputSchema):
    id: int
    username: str
    email: str
    phone: str | None
    role_id: int
    is_active: bool
    last_login: datetime | None
    created_at: datetime
    updated_at: datetime
