"""Body measurement models (WBS 1.2)."""

from __future__ import annotations

from datetime import date

from sqlalchemy import Date, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.base import TimestampMixin


class Measurement(TimestampMixin, Base):
    """A single dated body-measurement entry (WBS 1.2.1)."""

    __tablename__ = "measurements"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    taken_on: Mapped[date] = mapped_column(Date, index=True, nullable=False)

    weight_kg: Mapped[float | None] = mapped_column(Float, nullable=True)
    body_fat_pct: Mapped[float | None] = mapped_column(Float, nullable=True)
    notes: Mapped[str | None] = mapped_column(String(500), nullable=True)

    circumferences: Mapped[list["Circumference"]] = relationship(
        back_populates="measurement", cascade="all, delete-orphan"
    )


class Circumference(Base):
    """A body-part circumference attached to a measurement (stored in cm)."""

    __tablename__ = "circumferences"

    id: Mapped[int] = mapped_column(primary_key=True)
    measurement_id: Mapped[int] = mapped_column(
        ForeignKey("measurements.id", ondelete="CASCADE"), index=True, nullable=False
    )
    body_part: Mapped[str] = mapped_column(String(50), nullable=False)
    value_cm: Mapped[float] = mapped_column(Float, nullable=False)

    measurement: Mapped["Measurement"] = relationship(back_populates="circumferences")


class ProgressPhoto(TimestampMixin, Base):
    """Progress photo metadata (WBS 1.2.3).

    Stores a reference to the uploaded file. The signed-URL upload + thumbnail
    pipeline is a follow-up; this record is what the gallery reads.
    """

    __tablename__ = "progress_photos"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    taken_on: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    file_path: Mapped[str] = mapped_column(String(500), nullable=False)
    caption: Mapped[str | None] = mapped_column(String(200), nullable=True)
