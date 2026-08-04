"""Workout journal models (WBS 1.3)."""

from __future__ import annotations

from datetime import date

from sqlalchemy import Date, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.base import TimestampMixin


class WorkoutSession(TimestampMixin, Base):
    """A logged workout session (WBS 1.3.1)."""

    __tablename__ = "workout_sessions"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    performed_on: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    duration_min: Mapped[int | None] = mapped_column(Integer, nullable=True)
    notes: Mapped[str | None] = mapped_column(String(500), nullable=True)

    entries: Mapped[list["ExerciseEntry"]] = relationship(
        back_populates="session",
        cascade="all, delete-orphan",
        order_by="ExerciseEntry.position",
    )


class ExerciseEntry(Base):
    """An exercise performed within a session, holding its set logs."""

    __tablename__ = "exercise_entries"

    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(
        ForeignKey("workout_sessions.id", ondelete="CASCADE"), index=True, nullable=False
    )
    exercise_id: Mapped[int] = mapped_column(
        ForeignKey("exercises.id", ondelete="RESTRICT"), nullable=False
    )
    position: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    session: Mapped["WorkoutSession"] = relationship(back_populates="entries")
    sets: Mapped[list["SetLog"]] = relationship(
        back_populates="entry", cascade="all, delete-orphan", order_by="SetLog.set_number"
    )


class SetLog(Base):
    """A single set: reps, weight and optional RPE (WBS 1.3.2)."""

    __tablename__ = "set_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    entry_id: Mapped[int] = mapped_column(
        ForeignKey("exercise_entries.id", ondelete="CASCADE"), index=True, nullable=False
    )
    set_number: Mapped[int] = mapped_column(Integer, nullable=False)
    reps: Mapped[int] = mapped_column(Integer, nullable=False)
    weight_kg: Mapped[float] = mapped_column(Float, nullable=False)
    rpe: Mapped[float | None] = mapped_column(Float, nullable=True)

    entry: Mapped["ExerciseEntry"] = relationship(back_populates="sets")


class Routine(TimestampMixin, Base):
    """A reusable workout template (WBS 1.3.3)."""

    __tablename__ = "routines"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str | None] = mapped_column(String(500), nullable=True)

    items: Mapped[list["RoutineItem"]] = relationship(
        back_populates="routine", cascade="all, delete-orphan", order_by="RoutineItem.position"
    )


class RoutineItem(Base):
    __tablename__ = "routine_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    routine_id: Mapped[int] = mapped_column(
        ForeignKey("routines.id", ondelete="CASCADE"), index=True, nullable=False
    )
    exercise_id: Mapped[int] = mapped_column(
        ForeignKey("exercises.id", ondelete="RESTRICT"), nullable=False
    )
    position: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    target_sets: Mapped[int | None] = mapped_column(Integer, nullable=True)
    target_reps: Mapped[int | None] = mapped_column(Integer, nullable=True)

    routine: Mapped["Routine"] = relationship(back_populates="items")
