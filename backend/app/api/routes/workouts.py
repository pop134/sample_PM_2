"""Workout session logging (WBS 1.3.1 / 1.3.2)."""

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.deps import CurrentUser, DbSession
from app.models.workout import ExerciseEntry, SetLog, WorkoutSession
from app.schemas.workout import (
    WorkoutSessionCreate,
    WorkoutSessionRead,
    WorkoutSessionUpdate,
)

router = APIRouter()


def _build_entries(entries_in) -> list[ExerciseEntry]:
    return [
        ExerciseEntry(
            exercise_id=e.exercise_id,
            position=e.position,
            sets=[
                SetLog(
                    set_number=s.set_number,
                    reps=s.reps,
                    weight_kg=s.weight_kg,
                    rpe=s.rpe,
                )
                for s in e.sets
            ],
        )
        for e in entries_in
    ]


def _serialize(session: WorkoutSession) -> WorkoutSessionRead:
    read = WorkoutSessionRead.model_validate(session)
    read.total_volume_kg = round(
        sum(s.reps * s.weight_kg for entry in session.entries for s in entry.sets), 2
    )
    return read


def _owned_or_404(db: DbSession, user_id: int, session_id: int) -> WorkoutSession:
    session = db.get(WorkoutSession, session_id)
    if session is None or session.user_id != user_id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Workout session not found")
    return session


@router.post("", response_model=WorkoutSessionRead, status_code=status.HTTP_201_CREATED)
def create_session(
    payload: WorkoutSessionCreate, current_user: CurrentUser, db: DbSession
) -> WorkoutSessionRead:
    session = WorkoutSession(
        user_id=current_user.id,
        performed_on=payload.performed_on,
        duration_min=payload.duration_min,
        notes=payload.notes,
        entries=_build_entries(payload.entries),
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    return _serialize(session)


@router.get("", response_model=list[WorkoutSessionRead])
def list_sessions(current_user: CurrentUser, db: DbSession) -> list[WorkoutSessionRead]:
    sessions = db.scalars(
        select(WorkoutSession)
        .where(WorkoutSession.user_id == current_user.id)
        .order_by(WorkoutSession.performed_on.desc())
    ).all()
    return [_serialize(s) for s in sessions]


@router.get("/{session_id}", response_model=WorkoutSessionRead)
def get_session(
    session_id: int, current_user: CurrentUser, db: DbSession
) -> WorkoutSessionRead:
    return _serialize(_owned_or_404(db, current_user.id, session_id))


@router.put("/{session_id}", response_model=WorkoutSessionRead)
def update_session(
    session_id: int,
    payload: WorkoutSessionUpdate,
    current_user: CurrentUser,
    db: DbSession,
) -> WorkoutSessionRead:
    session = _owned_or_404(db, current_user.id, session_id)
    data = payload.model_dump(exclude_unset=True)
    entries = data.pop("entries", None)
    for field in ("performed_on", "duration_min", "notes"):
        if field in data:
            setattr(session, field, data[field])
    if entries is not None:
        session.entries = _build_entries(payload.entries)
    db.commit()
    db.refresh(session)
    return _serialize(session)


@router.delete("/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_session(session_id: int, current_user: CurrentUser, db: DbSession) -> None:
    session = _owned_or_404(db, current_user.id, session_id)
    db.delete(session)
    db.commit()
