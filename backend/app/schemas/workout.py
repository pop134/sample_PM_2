"""Workout journal schemas (WBS 1.3)."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class SetLogIn(BaseModel):
    set_number: int = Field(ge=1)
    reps: int = Field(ge=0)
    weight_kg: float = Field(ge=0)
    rpe: float | None = Field(default=None, ge=0, le=10)


class SetLogRead(SetLogIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ExerciseEntryIn(BaseModel):
    exercise_id: int
    position: int = 0
    sets: list[SetLogIn] = Field(default_factory=list)


class ExerciseEntryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    exercise_id: int
    position: int
    sets: list[SetLogRead]


class WorkoutSessionCreate(BaseModel):
    performed_on: date
    duration_min: int | None = Field(default=None, ge=0)
    notes: str | None = Field(default=None, max_length=500)
    entries: list[ExerciseEntryIn] = Field(default_factory=list)


class WorkoutSessionUpdate(BaseModel):
    performed_on: date | None = None
    duration_min: int | None = Field(default=None, ge=0)
    notes: str | None = Field(default=None, max_length=500)
    entries: list[ExerciseEntryIn] | None = None


class WorkoutSessionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    performed_on: date
    duration_min: int | None
    notes: str | None
    entries: list[ExerciseEntryRead]
    total_volume_kg: float = 0.0


# --- Routines ---


class RoutineItemIn(BaseModel):
    exercise_id: int
    position: int = 0
    target_sets: int | None = Field(default=None, ge=1)
    target_reps: int | None = Field(default=None, ge=1)


class RoutineItemRead(RoutineItemIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class RoutineCreate(BaseModel):
    name: str = Field(max_length=120)
    description: str | None = Field(default=None, max_length=500)
    items: list[RoutineItemIn] = Field(default_factory=list)


class RoutineRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    items: list[RoutineItemRead]
