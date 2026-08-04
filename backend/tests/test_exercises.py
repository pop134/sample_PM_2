"""Exercise catalogue tests (WBS 1.4)."""

from app.seed import seed_exercises


def test_seed_is_idempotent(client, db_session, auth_headers):
    # conftest builds tables; seed writes through SessionLocal, so point it here.
    from app import seed

    seed.SessionLocal = lambda: db_session  # type: ignore[assignment]

    first = seed_exercises()
    second = seed_exercises()
    assert first > 0
    assert second == 0


def _make(client, headers, **kw):
    return client.post("/api/v1/exercises", headers=headers, json=kw)


def test_create_and_search_exercise(client, auth_headers):
    _make(client, auth_headers, name="Barbell Squat", muscle_group="legs", equipment="barbell")
    _make(client, auth_headers, name="Bench Press", muscle_group="chest", equipment="barbell")

    resp = client.get("/api/v1/exercises", headers=auth_headers, params={"q": "squat"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == 1
    assert body["items"][0]["name"] == "Barbell Squat"


def test_filter_by_muscle_group(client, auth_headers):
    _make(client, auth_headers, name="Squat", muscle_group="legs", equipment="barbell")
    _make(client, auth_headers, name="Press", muscle_group="chest", equipment="barbell")

    resp = client.get("/api/v1/exercises", headers=auth_headers, params={"muscle_group": "chest"})
    assert resp.json()["total"] == 1


def test_duplicate_exercise_conflicts(client, auth_headers):
    _make(client, auth_headers, name="Squat", muscle_group="legs", equipment="barbell")
    dup = _make(client, auth_headers, name="Squat", muscle_group="legs", equipment="barbell")
    assert dup.status_code == 409
