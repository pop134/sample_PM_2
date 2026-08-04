"""Goals & reminders schemas (WBS 1.6)."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field

from app.models.goal import GoalType, ReminderChannel


class GoalCreate(BaseModel):
    type: GoalType
    label: str = Field(max_length=120)
    target_value: float
    target_date: date | None = None


class GoalUpdate(BaseModel):
    label: str | None = Field(default=None, max_length=120)
    target_value: float | None = None
    target_date: date | None = None
    achieved: bool | None = None


class GoalRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    type: GoalType
    label: str
    target_value: float
    target_date: date | None
    achieved: bool


class ReminderCreate(BaseModel):
    label: str = Field(max_length=120)
    cadence: str = Field(max_length=50)
    channel: ReminderChannel = ReminderChannel.email
    enabled: bool = True


class ReminderUpdate(BaseModel):
    label: str | None = Field(default=None, max_length=120)
    cadence: str | None = Field(default=None, max_length=50)
    channel: ReminderChannel | None = None
    enabled: bool | None = None


class ReminderRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    label: str
    cadence: str
    channel: ReminderChannel
    enabled: bool
