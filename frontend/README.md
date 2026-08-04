# Frontend — Body Measurement & Workout Journal

React + TypeScript single-page app built with Vite.

## Setup

```bash
npm install
cp .env.example .env       # point VITE_API_BASE_URL at the backend
npm run dev                # http://localhost:5173
```

The backend (see `../backend`) must be running for auth and profile calls to work.

## Scripts

| Command          | Description                          |
| ---------------- | ------------------------------------ |
| `npm run dev`    | Start the Vite dev server            |
| `npm run build`  | Type-check and produce a prod build  |
| `npm run test`   | Run the Vitest suite                 |
| `npm run lint`   | Lint with ESLint                     |

## Layout

```
src/
  api/         axios client (token refresh interceptor) + typed calls
  context/     AuthProvider / useAuth
  components/  Layout, ProtectedRoute
  pages/       Login, Register, Dashboard, Profile
  routes.tsx   route table with an auth guard
```

## Implemented (WBS 1.1)

- **1.1.3** Login & registration screens — forms with validation, JWT storage,
  auth guard redirecting unauthenticated users to `/login`, silent token refresh.
- **1.1.4** Profile settings page — edit display name, sex, height, birth date and
  unit preference, wired to the profile API via TanStack Query.

Dashboard placeholders mark where WBS 1.2–1.6 features attach.
