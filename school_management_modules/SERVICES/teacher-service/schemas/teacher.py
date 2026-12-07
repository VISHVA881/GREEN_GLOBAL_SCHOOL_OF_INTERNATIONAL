from datetime import date, datetime
from typing import Literal

from pydantic import EmailStr, Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class TeacherCreate(InputSchema):
    user_id: int | None = Field(None, gt=0)
    employee_no: str = Field(..., max_length=20, min_length=1)
    first_name: str = Field(..., max_length=50, min_length=1)
    last_name: str = Field(..., max_length=50, min_length=1)
    date_of_birth: date | None = None
    gender: Literal['male', 'female', 'other'] | None = None
    email: EmailStr = Field(..., max_length=100)
    phone: str = Field(..., max_length=15, min_length=1)
    address: str | None = Field(None, max_length=255)
    photo_url: str | None = Field(None, max_length=255)
    specialization: str | None = Field(None, max_length=100)
    experience_years: int | None = Field(None, ge=0)
    joining_date: date
    status: Literal['active', 'inactive', 'resigned'] | None = None


class TeacherUpdate(UpdateSchema):
    not_null: tuple = ("employee_no", "first_name", "last_name", "email", "phone", "experience_years", "joining_date", "status",)
    user_id: int | None = Field(None, gt=0)
    employee_no: str | None = Field(None, max_length=20, min_length=1)
    first_name: str | None = Field(None, max_length=50, min_length=1)
    last_name: str | None = Field(None, max_length=50, min_length=1)
    date_of_birth: date | None = None
    gender: Literal['male', 'female', 'other'] | None = None
    email: EmailStr | None = Field(None, max_length=100)
    phone: str | None = Field(None, max_length=15, min_length=1)
    address: str | None = Field(None, max_length=255)
    photo_url: str | None = Field(None, max_length=255)
    specialization: str | None = Field(None, max_length=100)
    experience_years: int | None = Field(None, ge=0)
    joining_date: date | None = None
    status: Literal['active', 'inactive', 'resigned'] | None = None


class TeacherOut(OutputSchema):
    id: int
    user_id: int | None
    employee_no: str
    first_name: str
    last_name: str
    date_of_birth: date | None
    gender: str | None
    email: str
    phone: str
    address: str | None
    photo_url: str | None
    specialization: str | None
    experience_years: int
    joining_date: date
    status: str
    created_at: datetime
    updated_at: datetime
