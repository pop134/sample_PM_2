"""Reminder preferences CRUD (WBS 1.6.2 / 1.6.4).

The actual scheduler (email / web push dispatch) is a follow-up; these endpoints
manage the reminder definitions the scheduler will read.
"""

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.deps import CurrentUser, DbSession
from app.models.goal import Reminder
from app.schemas.goal import ReminderCreate, ReminderRead, ReminderUpdate

router = APIRouter()


def _owned_or_404(db: DbSession, user_id: int, reminder_id: int) -> Reminder:
    reminder = db.get(Reminder, reminder_id)
    if reminder is None or reminder.user_id != user_id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Reminder not found")
    return reminder


@router.post("", response_model=ReminderRead, status_code=status.HTTP_201_CREATED)
def create_reminder(payload: ReminderCreate, current_user: CurrentUser, db: DbSession) -> Reminder:
    reminder = Reminder(user_id=current_user.id, **payload.model_dump())
    db.add(reminder)
    db.commit()
    db.refresh(reminder)
    return reminder


@router.get("", response_model=list[ReminderRead])
def list_reminders(current_user: CurrentUser, db: DbSession) -> list[Reminder]:
    return list(
        db.scalars(select(Reminder).where(Reminder.user_id == current_user.id)).all()
    )


@router.put("/{reminder_id}", response_model=ReminderRead)
def update_reminder(
    reminder_id: int, payload: ReminderUpdate, current_user: CurrentUser, db: DbSession
) -> Reminder:
    reminder = _owned_or_404(db, current_user.id, reminder_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(reminder, field, value)
    db.commit()
    db.refresh(reminder)
    return reminder


@router.delete("/{reminder_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reminder(reminder_id: int, current_user: CurrentUser, db: DbSession) -> None:
    reminder = _owned_or_404(db, current_user.id, reminder_id)
    db.delete(reminder)
    db.commit()
