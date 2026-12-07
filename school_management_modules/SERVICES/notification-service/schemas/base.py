from pydantic import BaseModel, ConfigDict, model_validator


class InputSchema(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class UpdateSchema(InputSchema):
    """All fields are optional, but required columns cannot be set to null."""
    not_null: tuple = ()

    @model_validator(mode="before")
    @classmethod
    def reject_null(cls, data):
        if isinstance(data, dict):
            blocked = cls.model_fields["not_null"].default
            bad = [key for key in blocked if key in data and data[key] is None]
            if bad:
                raise ValueError(f"These fields cannot be null: {', '.join(bad)}")
        return data


class OutputSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
