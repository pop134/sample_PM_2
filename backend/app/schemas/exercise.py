"""Exercise catalogue schemas (WBS 1.4)."""

from pydantic import BaseModel, ConfigDict, Field


class ExerciseBase(BaseModel):
    name: str = Field(max_length=120)
    muscle_group: str = Field(max_length=50)
    equipment: str = Field(max_length=50)
    instructions: str | None = None


class ExerciseCreate(ExerciseBase):
    pass


class ExerciseRead(ExerciseBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ExercisePage(BaseModel):
    items: list[ExerciseRead]
    total: int
    limit: int
    offset: int
