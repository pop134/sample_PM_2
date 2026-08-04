"""Progress analytics endpoints (WBS 1.5.1 / 1.5.2)."""

from fastapi import APIRouter

from app.deps import CurrentUser, DbSession
from app.schemas.analytics import MetricSeries, PersonalRecord, TrendDelta
from app.services import analytics

router = APIRouter()


@router.get("/weight-series", response_model=MetricSeries)
def weight_series(current_user: CurrentUser, db: DbSession) -> MetricSeries:
    return analytics.weight_series(db, current_user.id)


@router.get("/volume-series", response_model=MetricSeries)
def volume_series(current_user: CurrentUser, db: DbSession) -> MetricSeries:
    return analytics.workout_volume_series(db, current_user.id)


@router.get("/personal-records", response_model=list[PersonalRecord])
def personal_records(current_user: CurrentUser, db: DbSession) -> list[PersonalRecord]:
    return analytics.personal_records(db, current_user.id)


@router.get("/weight-trend", response_model=TrendDelta)
def weight_trend(current_user: CurrentUser, db: DbSession) -> TrendDelta:
    return analytics.weight_trend(db, current_user.id)
