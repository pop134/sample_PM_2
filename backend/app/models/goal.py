"""Goals & reminders models (WBS 1.6)."""

from __future__ import annotations

import enum
from datetime import date

from sqlalchemy import Boolean, Date, Enum, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.models.base import TimestampMixin


class GoalType(str, enum.Enum):
    target_weight = "target_weight"
    target_lift = "target_lift"
    workout_frequency = "workout_frequency"
    body_fat = "body_fat"


class ReminderChannel(str, enum.Enum):
    email = "email"
    push = "push"


class Goal(TimestampMixin, Base):
    __tablename__ = "goals"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    type: Mapped[GoalType] = mapped_column(Enum(GoalType), nullable=False)
    label: Mapped[str] = mapped_column(String(120), nullable=False)
    target_value: Mapped[float] = mapped_column(Float, nullable=False)
    target_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    achieved: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)


class Reminder(TimestampMixin, Base):
    __tablename__ = "reminders"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    label: Mapped[str] = mapped_column(String(120), nullable=False)
    # A cron-like or human cadence string, e.g. "weekly:mon" or "daily".
    cadence: Mapped[str] = mapped_column(String(50), nullable=False)
    channel: Mapped[ReminderChannel] = mapped_column(
        Enum(ReminderChannel), default=ReminderChannel.email, nullable=False
    )
    enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
