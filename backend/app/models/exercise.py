"""Exercise catalogue model (WBS 1.4)."""

from __future__ import annotations

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Exercise(Base):
    __tablename__ = "exercises"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    muscle_group: Mapped[str] = mapped_column(String(50), index=True, nullable=False)
    equipment: Mapped[str] = mapped_column(String(50), index=True, nullable=False)
    instructions: Mapped[str | None] = mapped_column(Text, nullable=True)
