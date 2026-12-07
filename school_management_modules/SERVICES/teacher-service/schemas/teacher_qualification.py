from datetime import datetime
from decimal import Decimal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class TeacherQualificationCreate(InputSchema):
    teacher_id: int = Field(..., gt=0)
    degree: str = Field(..., max_length=100, min_length=1)
    institution: str | None = Field(None, max_length=150)
    passing_year: int | None = Field(None, ge=1950, le=2100)
    percentage: Decimal | None = Field(None, max_digits=5, decimal_places=2, ge=0)


class TeacherQualificationUpdate(UpdateSchema):
    not_null: tuple = ("degree",)
    degree: str | None = Field(None, max_length=100, min_length=1)
    institution: str | None = Field(None, max_length=150)
    passing_year: int | None = Field(None, ge=1950, le=2100)
    percentage: Decimal | None = Field(None, max_digits=5, decimal_places=2, ge=0)


class TeacherQualificationOut(OutputSchema):
    id: int
    teacher_id: int
    degree: str
    institution: str | None
    passing_year: int | None
    percentage: Decimal | None
    created_at: datetime
    updated_at: datetime
