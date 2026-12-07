from datetime import date, datetime
from typing import Literal

from pydantic import EmailStr, Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class StudentCreate(InputSchema):
    user_id: int | None = Field(None, gt=0)
    admission_no: str = Field(..., max_length=20, min_length=1)
    first_name: str = Field(..., max_length=50, min_length=1)
    last_name: str = Field(..., max_length=50, min_length=1)
    date_of_birth: date
    gender: Literal['male', 'female', 'other']
    blood_group: str | None = Field(None, max_length=5)
    email: EmailStr | None = Field(None, max_length=100)
    phone: str | None = Field(None, max_length=15)
    address: str | None = Field(None, max_length=255)
    city: str | None = Field(None, max_length=50)
    pincode: str | None = Field(None, max_length=10)
    photo_url: str | None = Field(None, max_length=255)
    admission_date: date
    status: Literal['active', 'inactive', 'transferred', 'passed_out'] | None = None


class StudentUpdate(UpdateSchema):
    not_null: tuple = ("admission_no", "first_name", "last_name", "date_of_birth", "gender", "admission_date", "status",)
    user_id: int | None = Field(None, gt=0)
    admission_no: str | None = Field(None, max_length=20, min_length=1)
    first_name: str | None = Field(None, max_length=50, min_length=1)
    last_name: str | None = Field(None, max_length=50, min_length=1)
    date_of_birth: date | None = None
    gender: Literal['male', 'female', 'other'] | None = None
    blood_group: str | None = Field(None, max_length=5)
    email: EmailStr | None = Field(None, max_length=100)
    phone: str | None = Field(None, max_length=15)
    address: str | None = Field(None, max_length=255)
    city: str | None = Field(None, max_length=50)
    pincode: str | None = Field(None, max_length=10)
    photo_url: str | None = Field(None, max_length=255)
    admission_date: date | None = None
    status: Literal['active', 'inactive', 'transferred', 'passed_out'] | None = None


class StudentOut(OutputSchema):
    id: int
    user_id: int | None
    admission_no: str
    first_name: str
    last_name: str
    date_of_birth: date
    gender: str
    blood_group: str | None
    email: str | None
    phone: str | None
    address: str | None
    city: str | None
    pincode: str | None
    photo_url: str | None
    admission_date: date
    status: str
    created_at: datetime
    updated_at: datetime
