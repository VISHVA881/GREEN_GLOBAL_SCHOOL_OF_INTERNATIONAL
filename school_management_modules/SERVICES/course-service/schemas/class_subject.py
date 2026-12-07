from datetime import datetime

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class ClassSubjectCreate(InputSchema):
    class_id: int = Field(..., gt=0)
    subject_id: int = Field(..., gt=0)
    teacher_id: int | None = Field(None, gt=0)
    periods_per_week: int | None = Field(None, gt=0)


class ClassSubjectUpdate(UpdateSchema):
    not_null: tuple = ("class_id", "subject_id",)
    class_id: int | None = Field(None, gt=0)
    subject_id: int | None = Field(None, gt=0)
    teacher_id: int | None = Field(None, gt=0)
    periods_per_week: int | None = Field(None, gt=0)


class ClassSubjectOut(OutputSchema):
    id: int
    class_id: int
    subject_id: int
    teacher_id: int | None
    periods_per_week: int | None
    created_at: datetime
    updated_at: datetime
