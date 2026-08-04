# Architecture

## Overview

A classic client/server split:

```
┌────────────────┐        HTTPS / JSON        ┌────────────────────┐
│  React SPA     │  ───────────────────────▶  │  FastAPI backend    │
│  (Vite, TS)    │  ◀───────────────────────  │  (REST, JWT)        │
└────────────────┘                            └─────────┬──────────┘
                                                        │ SQLAlchemy
                                                        ▼
                                              ┌────────────────────┐
                                              │  PostgreSQL         │
                                              └────────────────────┘
```

## Backend (`backend/app`)

| Package        | Responsibility                                              |
| -------------- | ----------------------------------------------------------- |
| `core/`        | Settings, database session, security (JWT + hashing)        |
| `models/`      | SQLAlchemy ORM models (one module per domain)               |
| `schemas/`     | Pydantic request/response models                            |
| `api/`         | FastAPI routers, one per resource; assembled in `api/router.py` |
| `services/`    | Business logic that spans models (analytics, conversions…)  |
| `deps.py`      | Reusable FastAPI dependencies (current user, DB session)    |

Each WBS requirement maps to a model + schema + router + (optional) service.

## Frontend (`frontend/src`)

| Directory      | Responsibility                                              |
| -------------- | ----------------------------------------------------------- |
| `api/`         | Typed API client + TanStack Query hooks                     |
| `pages/`       | Route-level screens                                         |
| `components/`  | Reusable UI components                                      |
| `context/`     | Auth context + provider, unit-preference context            |
| `routes.tsx`   | Route table with auth guards                                |

## Auth flow

1. `POST /api/v1/auth/register` → creates user, returns access + refresh tokens.
2. `POST /api/v1/auth/login` → verifies password, returns tokens.
3. Access token (short-lived) sent as `Authorization: Bearer`.
4. `POST /api/v1/auth/refresh` exchanges a refresh token for a new access token.
5. Frontend stores tokens and attaches them via an Axios interceptor; a route
   guard redirects unauthenticated users to `/login`.

## Data model (target)

- `users`, `profiles`
- `measurements`, `progress_photos`
- `workout_sessions`, `exercise_entries`, `set_logs`, `routines`
- `exercises` (catalogue)
- `goals`, `reminders`
- Analytics are computed on the fly / cached, not stored as first-class rows.
