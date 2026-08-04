# Body Measurement & Workout Journal

An end-to-end web application for logging body measurements, progress photos, and
workout sessions, with analytics, goals and reminders.

This repository is a monorepo containing a **FastAPI** backend (`backend/`) and a
**React + TypeScript (Vite)** frontend (`frontend/`). Work is organised against the
project [Work Breakdown Structure](docs/WBS.md).

## Tech stack

| Layer      | Technology                                            |
| ---------- | ----------------------------------------------------- |
| Backend    | Python 3.11, FastAPI, SQLAlchemy 2.x, Pydantic v2     |
| Auth       | JWT access/refresh tokens, bcrypt password hashing    |
| Database   | PostgreSQL (SQLite for local/dev & tests)             |
| Frontend   | React 18, TypeScript, Vite, React Router, TanStack Query |
| Tests      | pytest (backend), Vitest + Testing Library (frontend) |
| Tooling    | Docker, docker-compose, GitHub Actions CI             |

## Repository layout

```
backend/    FastAPI application, models, API routers, services, tests
frontend/   Vite React app, pages, components, API client
docs/        WBS + architecture notes
.github/     CI workflows
```

## Quick start

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
uvicorn app.main:app --reload
# API docs at http://localhost:8000/docs
```

### Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
# App at http://localhost:5173
```

### Everything, via Docker

```bash
docker compose up --build
```

## Project phases

See [docs/WBS.md](docs/WBS.md) for the full breakdown. The **initial phase** delivers
the code base as a series of pull requests:

1. **Backend foundation** — app skeleton, config, DB, auth & profile (WBS 1.1).
2. **Frontend foundation** — routing, auth guard, login/register & profile (WBS 1.1).
3. **Domain scaffolding** — measurements, workouts, exercise library, analytics,
   goals & reminders models and API (WBS 1.2–1.6).
4. **DevOps & CI** — docker-compose, GitHub Actions pipeline (WBS 1.7).

## License

MIT — see [LICENSE](LICENSE).
