"""Seed the exercise catalogue (WBS 1.4.1).

Run as a module:  ``python -m app.seed``
Idempotent: existing exercises (matched by name) are skipped.
"""

from sqlalchemy import select

from app.core.database import SessionLocal, init_db
from app.models.exercise import Exercise

SEED_EXERCISES: list[dict[str, str]] = [
    {"name": "Barbell Back Squat", "muscle_group": "legs", "equipment": "barbell",
     "instructions": "Bar on upper back; squat to depth and drive up."},
    {"name": "Barbell Bench Press", "muscle_group": "chest", "equipment": "barbell",
     "instructions": "Lower bar to mid-chest and press to lockout."},
    {"name": "Conventional Deadlift", "muscle_group": "back", "equipment": "barbell",
     "instructions": "Hinge at the hips and lift the bar to standing."},
    {"name": "Overhead Press", "muscle_group": "shoulders", "equipment": "barbell",
     "instructions": "Press the bar overhead from the front rack."},
    {"name": "Barbell Row", "muscle_group": "back", "equipment": "barbell",
     "instructions": "Hinge and row the bar to the lower ribs."},
    {"name": "Pull-Up", "muscle_group": "back", "equipment": "bodyweight",
     "instructions": "Hang and pull the chin over the bar."},
    {"name": "Push-Up", "muscle_group": "chest", "equipment": "bodyweight",
     "instructions": "Lower the chest to the floor and press up."},
    {"name": "Dumbbell Curl", "muscle_group": "arms", "equipment": "dumbbell",
     "instructions": "Curl the dumbbells while keeping elbows fixed."},
    {"name": "Triceps Pushdown", "muscle_group": "arms", "equipment": "cable",
     "instructions": "Extend the elbows against cable resistance."},
    {"name": "Leg Press", "muscle_group": "legs", "equipment": "machine",
     "instructions": "Press the platform away and return under control."},
    {"name": "Romanian Deadlift", "muscle_group": "legs", "equipment": "barbell",
     "instructions": "Hinge with soft knees to stretch the hamstrings."},
    {"name": "Plank", "muscle_group": "core", "equipment": "bodyweight",
     "instructions": "Hold a rigid straight-body position on the forearms."},
]


def seed_exercises() -> int:
    """Insert any missing seed exercises. Returns the number inserted."""
    inserted = 0
    with SessionLocal() as db:
        existing = set(db.scalars(select(Exercise.name)).all())
        for row in SEED_EXERCISES:
            if row["name"] not in existing:
                db.add(Exercise(**row))
                inserted += 1
        db.commit()
    return inserted


if __name__ == "__main__":
    init_db()
    count = seed_exercises()
    print(f"Seeded {count} new exercise(s).")
