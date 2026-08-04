"""Analytics schemas (WBS 1.5)."""

from datetime import date

from pydantic import BaseModel


class SeriesPoint(BaseModel):
    bucket: date
    value: float


class MetricSeries(BaseModel):
    metric: str
    unit: str
    points: list[SeriesPoint]


class PersonalRecord(BaseModel):
    exercise_id: int
    exercise_name: str
    best_est_one_rep_max_kg: float
    max_volume_kg: float


class TrendDelta(BaseModel):
    metric: str
    latest: float | None
    previous: float | None
    delta: float | None
