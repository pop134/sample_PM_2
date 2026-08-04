"""Profile CRUD endpoints (WBS 1.1.2)."""

from fastapi import APIRouter, HTTPException, status

from app.deps import CurrentUser, DbSession
from app.models.profile import Profile
from app.schemas.profile import ProfileRead, ProfileUpdate

router = APIRouter()


@router.get("", response_model=ProfileRead, summary="Get my profile")
def get_profile(current_user: CurrentUser, db: DbSession) -> Profile:
    profile = current_user.profile
    if profile is None:
        # Self-heal for accounts created before profiles existed.
        profile = Profile(user_id=current_user.id)
        db.add(profile)
        db.commit()
        db.refresh(profile)
    return profile


@router.put("", response_model=ProfileRead, summary="Update my profile")
def update_profile(payload: ProfileUpdate, current_user: CurrentUser, db: DbSession) -> Profile:
    profile = current_user.profile
    if profile is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Profile not found")

    updates = payload.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(profile, field, value)
    db.commit()
    db.refresh(profile)
    return profile
