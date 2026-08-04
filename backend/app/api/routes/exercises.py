"""Exercise catalogue: search & filter (WBS 1.4.1 / 1.4.2)."""

from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy import func, select

from app.deps import CurrentUser, DbSession
from app.models.exercise import Exercise
from app.schemas.exercise import ExerciseCreate, ExercisePage, ExerciseRead

router = APIRouter()


@router.get("", response_model=ExercisePage, summary="Search & filter exercises")
def list_exercises(
    db: DbSession,
    _user: CurrentUser,
    q: str | None = Query(default=None, description="Name search (case-insensitive)"),
    muscle_group: str | None = None,
    equipment: str | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> ExercisePage:
    stmt = select(Exercise)
    if q:
        stmt = stmt.where(Exercise.name.ilike(f"%{q}%"))
    if muscle_group:
        stmt = stmt.where(Exercise.muscle_group == muscle_group)
    if equipment:
        stmt = stmt.where(Exercise.equipment == equipment)

    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    items = db.scalars(stmt.order_by(Exercise.name).limit(limit).offset(offset)).all()
    return ExercisePage(items=list(items), total=total, limit=limit, offset=offset)


@router.get("/{exercise_id}", response_model=ExerciseRead)
def get_exercise(exercise_id: int, db: DbSession, _user: CurrentUser) -> Exercise:
    ex = db.get(Exercise, exercise_id)
    if ex is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Exercise not found")
    return ex


@router.post("", response_model=ExerciseRead, status_code=status.HTTP_201_CREATED)
def create_exercise(payload: ExerciseCreate, db: DbSession, _user: CurrentUser) -> Exercise:
    exists = db.scalar(select(Exercise).where(Exercise.name == payload.name))
    if exists:
        raise HTTPException(status.HTTP_409_CONFLICT, "Exercise already exists")
    ex = Exercise(**payload.model_dump())
    db.add(ex)
    db.commit()
    db.refresh(ex)
    return ex
