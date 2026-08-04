"""Reusable routines / templates (WBS 1.3.3)."""

from datetime import date

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.deps import CurrentUser, DbSession
from app.models.workout import ExerciseEntry, Routine, RoutineItem, WorkoutSession
from app.schemas.workout import RoutineCreate, RoutineRead, WorkoutSessionRead

router = APIRouter()


def _owned_or_404(db: DbSession, user_id: int, routine_id: int) -> Routine:
    routine = db.get(Routine, routine_id)
    if routine is None or routine.user_id != user_id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Routine not found")
    return routine


@router.post("", response_model=RoutineRead, status_code=status.HTTP_201_CREATED)
def create_routine(payload: RoutineCreate, current_user: CurrentUser, db: DbSession) -> Routine:
    routine = Routine(
        user_id=current_user.id,
        name=payload.name,
        description=payload.description,
        items=[
            RoutineItem(
                exercise_id=i.exercise_id,
                position=i.position,
                target_sets=i.target_sets,
                target_reps=i.target_reps,
            )
            for i in payload.items
        ],
    )
    db.add(routine)
    db.commit()
    db.refresh(routine)
    return routine


@router.get("", response_model=list[RoutineRead])
def list_routines(current_user: CurrentUser, db: DbSession) -> list[Routine]:
    return list(
        db.scalars(
            select(Routine).where(Routine.user_id == current_user.id).order_by(Routine.name)
        ).all()
    )


@router.get("/{routine_id}", response_model=RoutineRead)
def get_routine(routine_id: int, current_user: CurrentUser, db: DbSession) -> Routine:
    return _owned_or_404(db, current_user.id, routine_id)


@router.delete("/{routine_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_routine(routine_id: int, current_user: CurrentUser, db: DbSession) -> None:
    routine = _owned_or_404(db, current_user.id, routine_id)
    db.delete(routine)
    db.commit()


@router.post("/{routine_id}/instantiate", response_model=WorkoutSessionRead, status_code=201)
def instantiate_session(
    routine_id: int, current_user: CurrentUser, db: DbSession
) -> WorkoutSessionRead:
    """Create a new (empty-set) workout session from a routine's exercises."""
    routine = _owned_or_404(db, current_user.id, routine_id)
    session = WorkoutSession(
        user_id=current_user.id,
        performed_on=date.today(),
        notes=f"From routine: {routine.name}",
        entries=[
            ExerciseEntry(exercise_id=item.exercise_id, position=item.position)
            for item in routine.items
        ],
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    read = WorkoutSessionRead.model_validate(session)
    read.total_volume_kg = 0.0
    return read
