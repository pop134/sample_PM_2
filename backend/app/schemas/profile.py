"""Profile schemas (WBS 1.1.2)."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field

from app.models.profile import Sex, UnitSystem


class ProfileBase(BaseModel):
    display_name: str | None = Field(default=None, max_length=120)
    sex: Sex | None = None
    height_cm: float | None = Field(default=None, gt=0, lt=300)
    birth_date: date | None = None
    units: UnitSystem = UnitSystem.metric


class ProfileUpdate(BaseModel):
    """All fields optional — supports partial (PATCH-style) updates."""

    display_name: str | None = Field(default=None, max_length=120)
    sex: Sex | None = None
    height_cm: float | None = Field(default=None, gt=0, lt=300)
    birth_date: date | None = None
    units: UnitSystem | None = None


class ProfileRead(ProfileBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
