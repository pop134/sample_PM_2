"""ORM models. Importing this package registers every model on ``Base.metadata``."""

from app.models.exercise import Exercise
from app.models.goal import Goal, Reminder
from app.models.measurement import Circumference, Measurement, ProgressPhoto
from app.models.profile import Profile
from app.models.user import User
from app.models.workout import (
    ExerciseEntry,
    Routine,
    RoutineItem,
    SetLog,
    WorkoutSession,
)

__all__ = [
    "User",
    "Profile",
    "Measurement",
    "Circumference",
    "ProgressPhoto",
    "Exercise",
    "WorkoutSession",
    "ExerciseEntry",
    "SetLog",
    "Routine",
    "RoutineItem",
    "Goal",
    "Reminder",
]
