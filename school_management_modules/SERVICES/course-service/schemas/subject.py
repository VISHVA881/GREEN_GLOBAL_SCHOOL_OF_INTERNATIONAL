from datetime import datetime
from typing import Literal

from pydantic import Field

from schemas.base import InputSchema, OutputSchema, UpdateSchema


class SubjectCreate(InputSchema):
    subject_code: str = Field(..., max_length=20, min_length=1)
    subject_name: str = Field(..., max_length=100, min_length=1)
    description: str | None = None
    subject_type: Literal['theory', 'practical', 'activity'] | None = None


class SubjectUpdate(UpdateSchema):
    not_null: tuple = ("subject_code", "subject_name", "subject_type",)
    subject_code: str | None = Field(None, max_length=20, min_length=1)
    subject_name: str | None = Field(None, max_length=100, min_length=1)
    description: str | None = None
    subject_type: Literal['theory', 'practical', 'activity'] | None = None


class SubjectOut(OutputSchema):
    id: int
    subject_code: str
    subject_name: str
    description: str | None
    subject_type: str
    created_at: datetime
    updated_at: datetime
