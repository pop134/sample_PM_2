# Work Breakdown Structure — Body Measurement & Workout Journal

Derived from `Body_Measurement_Workout_Journal_WBS.xlsx`. `[BE]` = backend/API,
`[FE]` = frontend/UI.

## 1. Body Measurement & Workout Journal Web App

End-to-end web application for logging body measurements, progress photos, and
workout sessions, with analytics, goals and reminders.

### 1.1 User Authentication & Profile Management — *High*
Account creation, secure login, and user profile (units, gender, height, birth date).

| Code | Task | Complexity | Depends on |
| ---- | ---- | ---------- | ---------- |
| 1.1.1 | [BE] Auth service & JWT sessions — registration, login, password hashing, JWT issue/refresh, email verification | Medium | – |
| 1.1.2 | [BE] User profile API — CRUD for profile: display name, sex, height, birth date, preferred units | Medium | 1.1.1 |
| 1.1.3 | [FE] Login & registration screens — forms, client validation, JWT storage & auth guard | Medium | 1.1.1 |
| 1.1.4 | [FE] Profile settings page — edit profile fields and unit preferences | Medium | 1.1.2, 1.1.3 |

### 1.2 Body Measurement Tracking — *High*
Log weight, body-fat %, and circumference measurements over time, plus progress photos.

| Code | Task | Complexity | Depends on |
| ---- | ---- | ---------- | ---------- |
| 1.2.1 | [BE] Measurement data model & API | Medium | 1.1.2 |
| 1.2.2 | [BE] History query & unit conversion | Medium | 1.2.1 |
| 1.2.3 | [BE] Progress photo upload & storage | High | 1.2.1 |
| 1.2.4 | [FE] Measurement entry form | Medium | 1.2.1 |
| 1.2.5 | [FE] Measurement history view | Medium | 1.2.2, 1.2.4 |
| 1.2.6 | [FE] Progress photo gallery | Medium | 1.2.3 |

### 1.3 Workout Journal & Logging — *High*
Log workout sessions, exercises, sets/reps/weight, and reusable routines.

| Code | Task | Complexity | Depends on |
| ---- | ---- | ---------- | ---------- |
| 1.3.1 | [BE] Workout session model & API | High | 1.1.2 |
| 1.3.2 | [BE] Set / rep / weight logging API | Medium | 1.3.1 |
| 1.3.3 | [BE] Routine / template API | Medium | 1.3.1 |
| 1.3.4 | [FE] Active workout logging UI | High | 1.3.2 |
| 1.3.5 | [FE] Workout history & detail | Medium | 1.3.2 |
| 1.3.6 | [FE] Routine builder UI | Medium | 1.3.3 |

### 1.4 Exercise Library — *Medium*
Searchable catalogue of exercises with muscle groups, equipment, and instructions.

| Code | Task | Complexity | Depends on |
| ---- | ---- | ---------- | ---------- |
| 1.4.1 | [BE] Exercise catalogue model & seed | Medium | 1.1.1 |
| 1.4.2 | [BE] Exercise search & filter API | Medium | 1.4.1 |
| 1.4.3 | [FE] Exercise browse & search UI | Medium | 1.4.2 |

### 1.5 Progress Analytics & Dashboard — *High*
Aggregate measurements and workouts into trends, personal records, and charts.

| Code | Task | Complexity | Depends on |
| ---- | ---- | ---------- | ---------- |
| 1.5.1 | [BE] Analytics aggregation service | High | 1.2.2, 1.3.2 |
| 1.5.2 | [BE] Personal records & trends API | Medium | 1.5.1 |
| 1.5.3 | [FE] Dashboard layout & summary cards | Medium | 1.5.1 |
| 1.5.4 | [FE] Measurement & strength charts | High | 1.5.2, 1.5.3 |

### 1.6 Goals & Reminders — *Medium*
Set target goals and receive reminders / notifications to log and train.

| Code | Task | Complexity | Depends on |
| ---- | ---- | ---------- | ---------- |
| 1.6.1 | [BE] Goals model & API | Medium | 1.2.1, 1.3.1 |
| 1.6.2 | [BE] Reminder & notification scheduler | High | 1.6.1 |
| 1.6.3 | [FE] Goal setting & tracking UI | Medium | 1.6.1 |
| 1.6.4 | [FE] Notification preferences UI | Low | 1.6.2 |

### 1.7 QA, Testing & Deployment — *High*
Automated testing, CI/CD, and production release of the application.

| Code | Task | Complexity | Depends on |
| ---- | ---- | ---------- | ---------- |
| 1.7.1 | [BE] API integration & unit tests | High | 1.5.2, 1.6.2 |
| 1.7.2 | [FE] Component & end-to-end tests | Medium | 1.5.4, 1.6.4 |
| 1.7.3 | [BE] CI/CD pipeline & deployment | High | 1.7.1 |
| 1.7.4 | [FE] Production build & release | Medium | 1.7.2, 1.7.3 |
