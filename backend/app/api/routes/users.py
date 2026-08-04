"""Current-user endpoint (WBS 1.1.1)."""

from fastapi import APIRouter

from app.deps import CurrentUser
from app.schemas.user import UserRead

router = APIRouter()


@router.get("/me", response_model=UserRead, summary="Get the authenticated user")
def read_me(current_user: CurrentUser) -> object:
    return current_user
