"""Body-measurement CRUD & history (WBS 1.2.1 / 1.2.2)."""

from datetime import date

from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy import select

from app.deps import CurrentUser, DbSession
from app.models.measurement import Circumference, Measurement
from app.schemas.measurement import MeasurementCreate, MeasurementRead, MeasurementUpdate

router = APIRouter()


def _owned_or_404(db: DbSession, user_id: int, measurement_id: int) -> Measurement:
    m = db.get(Measurement, measurement_id)
    if m is None or m.user_id != user_id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Measurement not found")
    return m


@router.post("", response_model=MeasurementRead, status_code=status.HTTP_201_CREATED)
def create_measurement(
    payload: MeasurementCreate, current_user: CurrentUser, db: DbSession
) -> Measurement:
    m = Measurement(
        user_id=current_user.id,
        taken_on=payload.taken_on,
        weight_kg=payload.weight_kg,
        body_fat_pct=payload.body_fat_pct,
        notes=payload.notes,
        circumferences=[
            Circumference(body_part=c.body_part, value_cm=c.value_cm)
            for c in payload.circumferences
        ],
    )
    db.add(m)
    db.commit()
    db.refresh(m)
    return m


@router.get("", response_model=list[MeasurementRead])
def list_measurements(
    current_user: CurrentUser,
    db: DbSession,
    date_from: date | None = Query(default=None),
    date_to: date | None = Query(default=None),
) -> list[Measurement]:
    stmt = select(Measurement).where(Measurement.user_id == current_user.id)
    if date_from:
        stmt = stmt.where(Measurement.taken_on >= date_from)
    if date_to:
        stmt = stmt.where(Measurement.taken_on <= date_to)
    stmt = stmt.order_by(Measurement.taken_on.desc())
    return list(db.scalars(stmt).all())


@router.get("/latest", response_model=MeasurementRead)
def latest_measurement(current_user: CurrentUser, db: DbSession) -> Measurement:
    m = db.scalars(
        select(Measurement)
        .where(Measurement.user_id == current_user.id)
        .order_by(Measurement.taken_on.desc())
        .limit(1)
    ).first()
    if m is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "No measurements yet")
    return m


@router.get("/{measurement_id}", response_model=MeasurementRead)
def get_measurement(measurement_id: int, current_user: CurrentUser, db: DbSession) -> Measurement:
    return _owned_or_404(db, current_user.id, measurement_id)


@router.put("/{measurement_id}", response_model=MeasurementRead)
def update_measurement(
    measurement_id: int, payload: MeasurementUpdate, current_user: CurrentUser, db: DbSession
) -> Measurement:
    m = _owned_or_404(db, current_user.id, measurement_id)
    data = payload.model_dump(exclude_unset=True)
    circumferences = data.pop("circumferences", None)
    for field, value in data.items():
        setattr(m, field, value)
    if circumferences is not None:
        m.circumferences = [
            Circumference(body_part=c["body_part"], value_cm=c["value_cm"])
            for c in circumferences
        ]
    db.commit()
    db.refresh(m)
    return m


@router.delete("/{measurement_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_measurement(measurement_id: int, current_user: CurrentUser, db: DbSession) -> None:
    m = _owned_or_404(db, current_user.id, measurement_id)
    db.delete(m)
    db.commit()
