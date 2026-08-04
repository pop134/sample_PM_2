"""Analytics aggregation service (WBS 1.5).

Rolls measurement and workout data into time-bucketed series, and computes
personal records and trend deltas. Kept dependency-light so it is easy to test.
"""

from __future__ import annotations

from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.exercise import Exercise
from app.models.measurement import Measurement
from app.models.workout import ExerciseEntry, SetLog, WorkoutSession
from app.schemas.analytics import MetricSeries, PersonalRecord, SeriesPoint, TrendDelta


def epley_one_rep_max(weight_kg: float, reps: int) -> float:
    """Estimate a one-rep max using the Epley formula."""
    if reps <= 0:
        return 0.0
    if reps == 1:
        return weight_kg
    return weight_kg * (1 + reps / 30)


def weight_series(db: Session, user_id: int) -> MetricSeries:
    """Body-weight over time (one point per recorded measurement)."""
    rows = db.scalars(
        select(Measurement)
        .where(Measurement.user_id == user_id, Measurement.weight_kg.is_not(None))
        .order_by(Measurement.taken_on)
    ).all()
    points = [SeriesPoint(bucket=m.taken_on, value=round(m.weight_kg, 2)) for m in rows]
    return MetricSeries(metric="weight", unit="kg", points=points)


def workout_volume_series(db: Session, user_id: int) -> MetricSeries:
    """Total volume (sum of reps * weight) per workout session date."""
    sessions = db.scalars(
        select(WorkoutSession)
        .where(WorkoutSession.user_id == user_id)
        .order_by(WorkoutSession.performed_on)
    ).all()

    by_date: dict[date, float] = {}
    for session in sessions:
        volume = sum(
            s.reps * s.weight_kg for entry in session.entries for s in entry.sets
        )
        by_date[session.performed_on] = by_date.get(session.performed_on, 0.0) + volume

    points = [SeriesPoint(bucket=d, value=round(v, 2)) for d, v in sorted(by_date.items())]
    return MetricSeries(metric="workout_volume", unit="kg", points=points)


def personal_records(db: Session, user_id: int) -> list[PersonalRecord]:
    """Best estimated 1RM and max single-set volume per exercise (WBS 1.5.2)."""
    rows = db.execute(
        select(SetLog, ExerciseEntry.exercise_id, Exercise.name)
        .join(ExerciseEntry, SetLog.entry_id == ExerciseEntry.id)
        .join(WorkoutSession, ExerciseEntry.session_id == WorkoutSession.id)
        .join(Exercise, ExerciseEntry.exercise_id == Exercise.id)
        .where(WorkoutSession.user_id == user_id)
    ).all()

    best: dict[int, PersonalRecord] = {}
    for set_log, exercise_id, exercise_name in rows:
        est = epley_one_rep_max(set_log.weight_kg, set_log.reps)
        vol = set_log.reps * set_log.weight_kg
        current = best.get(exercise_id)
        if current is None:
            best[exercise_id] = PersonalRecord(
                exercise_id=exercise_id,
                exercise_name=exercise_name,
                best_est_one_rep_max_kg=round(est, 2),
                max_volume_kg=round(vol, 2),
            )
        else:
            current.best_est_one_rep_max_kg = round(
                max(current.best_est_one_rep_max_kg, est), 2
            )
            current.max_volume_kg = round(max(current.max_volume_kg, vol), 2)
    return list(best.values())


def weight_trend(db: Session, user_id: int) -> TrendDelta:
    """Delta between the two most recent body-weight measurements."""
    rows = db.scalars(
        select(Measurement)
        .where(Measurement.user_id == user_id, Measurement.weight_kg.is_not(None))
        .order_by(Measurement.taken_on.desc())
        .limit(2)
    ).all()
    latest = rows[0].weight_kg if rows else None
    previous = rows[1].weight_kg if len(rows) > 1 else None
    delta = round(latest - previous, 2) if latest is not None and previous is not None else None
    return TrendDelta(metric="weight", latest=latest, previous=previous, delta=delta)
