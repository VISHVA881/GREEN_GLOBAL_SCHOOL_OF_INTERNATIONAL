from datetime import datetime

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class SchoolClassCreate(InputSchema):
    class_name: str = Field(..., max_length=20, min_length=1)
    section: str = Field(..., max_length=5, min_length=1)
    academic_year: str = Field(..., pattern=r"^\d{4}-\d{2}$")
    class_teacher_id: int | None = Field(None, gt=0)
    room_no: str | None = Field(None, max_length=10)
    capacity: int | None = Field(None, gt=0)


class SchoolClassUpdate(UpdateSchema):
    not_null: tuple = ("class_name", "section", "academic_year", "capacity",)
    class_name: str | None = Field(None, max_length=20, min_length=1)
    section: str | None = Field(None, max_length=5, min_length=1)
    academic_year: str | None = Field(None, pattern=r"^\d{4}-\d{2}$")
    class_teacher_id: int | None = Field(None, gt=0)
    room_no: str | None = Field(None, max_length=10)
    capacity: int | None = Field(None, gt=0)


class SchoolClassOut(OutputSchema):
    id: int
    class_name: str
    section: str
    academic_year: str
    class_teacher_id: int | None
    room_no: str | None
    capacity: int
    created_at: datetime
    updated_at: datetime
