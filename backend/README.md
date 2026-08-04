# Backend — Body Measurement & Workout Journal

FastAPI service. See [../docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md) for the big picture.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
uvicorn app.main:app --reload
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
  api/       routers (assembled in api/router.py)
  deps.py    shared dependencies (DB session, current user)
  main.py    app factory
tests/       pytest suite
```

## Implemented (WBS 1.1)

- **1.1.1** Auth service & JWT sessions — `POST /api/v1/auth/{register,login,refresh}`,
  `GET /api/v1/users/me`. Passwords hashed with bcrypt; access + refresh JWTs.
- **1.1.2** User profile API — `GET /api/v1/profile`, `PUT /api/v1/profile`.

Email verification issues an `is_verified` flag; the token issue/consume flow is a
tracked follow-up.
