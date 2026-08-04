"""Analytics tests (WBS 1.5)."""

import pytest

from app.services.analytics import epley_one_rep_max


def test_epley_formula():
    assert epley_one_rep_max(100, 1) == 100
    assert epley_one_rep_max(100, 0) == 0.0
    assert round(epley_one_rep_max(100, 5), 2) == round(100 * (1 + 5 / 30), 2)


@pytest.fixture()
def exercise_id(client, auth_headers):
    return client.post(
        "/api/v1/exercises",
        headers=auth_headers,
        json={"name": "Squat", "muscle_group": "legs", "equipment": "barbell"},
    ).json()["id"]


def test_weight_series_and_trend(client, auth_headers):
    for d, w in [("2026-07-01", 82.0), ("2026-08-01", 80.0)]:
        client.post(
            "/api/v1/measurements",
            headers=auth_headers,
            json={"taken_on": d, "weight_kg": w},
        )
    series = client.get("/api/v1/analytics/weight-series", headers=auth_headers).json()
    assert [p["value"] for p in series["points"]] == [82.0, 80.0]

    trend = client.get("/api/v1/analytics/weight-trend", headers=auth_headers).json()
    assert trend["latest"] == 80.0
    assert trend["previous"] == 82.0
    assert trend["delta"] == -2.0


def test_personal_records(client, auth_headers, exercise_id):
    client.post(
        "/api/v1/workouts",
        headers=auth_headers,
        json={
            "performed_on": "2026-08-01",
            "entries": [
                {
                    "exercise_id": exercise_id,
                    "sets": [
                        {"set_number": 1, "reps": 5, "weight_kg": 100},
                        {"set_number": 2, "reps": 3, "weight_kg": 110},
                    ],
                }
            ],
        },
    )
    prs = client.get("/api/v1/analytics/personal-records", headers=auth_headers).json()
    assert len(prs) == 1
    pr = prs[0]
    assert pr["exercise_id"] == exercise_id
    # Best 1RM comes from the heavier set (110x3).
    assert pr["best_est_one_rep_max_kg"] == round(110 * (1 + 3 / 30), 2)
    assert pr["max_volume_kg"] == 500.0  # 5 * 100
