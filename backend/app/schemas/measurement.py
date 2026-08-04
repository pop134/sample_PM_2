"""Measurement schemas (WBS 1.2)."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class CircumferenceIn(BaseModel):
    body_part: str = Field(max_length=50)
    value_cm: float = Field(gt=0)


class CircumferenceRead(CircumferenceIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class MeasurementCreate(BaseModel):
    taken_on: date
    weight_kg: float | None = Field(default=None, gt=0)
    body_fat_pct: float | None = Field(default=None, ge=0, le=100)
    notes: str | None = Field(default=None, max_length=500)
    circumferences: list[CircumferenceIn] = Field(default_factory=list)


class MeasurementUpdate(BaseModel):
    taken_on: date | None = None
    weight_kg: float | None = Field(default=None, gt=0)
    body_fat_pct: float | None = Field(default=None, ge=0, le=100)
    notes: str | None = Field(default=None, max_length=500)
    circumferences: list[CircumferenceIn] | None = None


class MeasurementRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    taken_on: date
    weight_kg: float | None
    body_fat_pct: float | None
    notes: str | None
    circumferences: list[CircumferenceRead]


class ProgressPhotoRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    taken_on: date
    file_path: str
    caption: str | None
