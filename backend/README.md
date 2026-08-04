# Backend — Body Measurement & Workout Journal

FastAPI service. See [../docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md) for the big picture.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
uvicorn app.main:app --reload
python -m app.seed          # optional: load the exercise catalogue
```

- Interactive API docs: http://localhost:8000/docs
- OpenAPI schema: http://localhost:8000/api/v1/openapi.json

## Tests

```bash
pytest
```

Tests run against an in-memory SQLite database; no external services required.

## Layout

```
app/
  core/      config, database session, security (JWT + hashing)
  models/    SQLAlchemy models
  schemas/   Pydantic request/response models
  services/  business logic (unit conversion, analytics)
  api/       routers (assembled in api/router.py)
  seed.py    exercise catalogue seed
  deps.py    shared dependencies (DB session, current user)
  main.py    app factory
tests/       pytest suite
```

## Endpoints by WBS requirement

| WBS | Area | Endpoints |
| --- | --- | --- |
| 1.1 | Auth & profile | `/auth/*`, `/users/me`, `/profile` |
| 1.2 | Measurements | `/measurements` (CRUD, date-range, `/latest`), `/photos` (upload, gallery) |
| 1.3 | Workouts | `/workouts` (CRUD, volume), `/routines` (CRUD, `/instantiate`) |
| 1.4 | Exercise library | `/exercises` (search, filter, paginate) |
| 1.5 | Analytics | `/analytics/{weight-series,volume-series,personal-records,weight-trend}` |
| 1.6 | Goals & reminders | `/goals`, `/reminders` |

## Follow-ups (tracked)

- Email-verification token issue/consume flow (1.1.1).
- Progress photos currently write to local disk; production swaps in signed-URL
  object storage + thumbnails (1.2.3).
- Reminder scheduler / dispatch job for email & web push (1.6.2).
- Alembic migrations replacing dev-time `create_all` (1.7.3).
