"""Workout logging + volume tests (WBS 1.3)."""

import pytest


@pytest.fixture()
def exercise_id(client, auth_headers):
    resp = client.post(
        "/api/v1/exercises",
        headers=auth_headers,
        json={"name": "Squat", "muscle_group": "legs", "equipment": "barbell"},
    )
    return resp.json()["id"]


def test_create_session_computes_volume(client, auth_headers, exercise_id):
    resp = client.post(
        "/api/v1/workouts",
        headers=auth_headers,
        json={
            "performed_on": "2026-08-01",
            "duration_min": 60,
            "entries": [
                {
                    "exercise_id": exercise_id,
                    "position": 0,
                    "sets": [
                        {"set_number": 1, "reps": 5, "weight_kg": 100},
                        {"set_number": 2, "reps": 5, "weight_kg": 100},
                    ],
                }
            ],
        },
    )
    assert resp.status_code == 201
    body = resp.json()
    # 5*100 + 5*100 = 1000
    assert body["total_volume_kg"] == 1000.0
    assert len(body["entries"][0]["sets"]) == 2


def test_list_and_get_session(client, auth_headers, exercise_id):
    created = client.post(
        "/api/v1/workouts",
        headers=auth_headers,
        json={"performed_on": "2026-08-02", "entries": []},
    ).json()
    assert client.get("/api/v1/workouts", headers=auth_headers).json()[0]["id"] == created["id"]
    assert client.get(f"/api/v1/workouts/{created['id']}", headers=auth_headers).status_code == 200


def test_delete_session(client, auth_headers, exercise_id):
    created = client.post(
        "/api/v1/workouts",
        headers=auth_headers,
        json={"performed_on": "2026-08-02", "entries": []},
    ).json()
    assert client.delete(f"/api/v1/workouts/{created['id']}", headers=auth_headers).status_code == 204
    assert client.get(f"/api/v1/workouts/{created['id']}", headers=auth_headers).status_code == 404


def test_routine_instantiate_creates_session(client, auth_headers, exercise_id):
    routine = client.post(
        "/api/v1/routines",
        headers=auth_headers,
        json={
            "name": "Leg Day",
            "items": [{"exercise_id": exercise_id, "position": 0, "target_sets": 3}],
        },
    ).json()
    resp = client.post(f"/api/v1/routines/{routine['id']}/instantiate", headers=auth_headers)
    assert resp.status_code == 201
    body = resp.json()
    assert body["entries"][0]["exercise_id"] == exercise_id
    assert "Leg Day" in body["notes"]
