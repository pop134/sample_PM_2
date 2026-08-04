"""Top-level API v1 router. Domain routers are mounted here."""

from fastapi import APIRouter

from app.api.routes import (
    analytics,
    auth,
    exercises,
    goals,
    health,
    measurements,
    photos,
    profile,
    reminders,
    routines,
    users,
    workouts,
)

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(profile.router, prefix="/profile", tags=["profile"])
api_router.include_router(measurements.router, prefix="/measurements", tags=["measurements"])
api_router.include_router(photos.router, prefix="/photos", tags=["photos"])
api_router.include_router(exercises.router, prefix="/exercises", tags=["exercises"])
api_router.include_router(workouts.router, prefix="/workouts", tags=["workouts"])
api_router.include_router(routines.router, prefix="/routines", tags=["routines"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
api_router.include_router(goals.router, prefix="/goals", tags=["goals"])
api_router.include_router(reminders.router, prefix="/reminders", tags=["reminders"])
