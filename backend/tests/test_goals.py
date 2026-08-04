"""Goals & reminders tests (WBS 1.6)."""


def test_goal_crud(client, auth_headers):
    created = client.post(
        "/api/v1/goals",
        headers=auth_headers,
        json={"type": "target_weight", "label": "Cut to 78kg", "target_value": 78,
              "target_date": "2026-12-01"},
    )
    assert created.status_code == 201
    goal_id = created.json()["id"]

    updated = client.put(
        f"/api/v1/goals/{goal_id}", headers=auth_headers, json={"achieved": True}
    )
    assert updated.json()["achieved"] is True

    assert len(client.get("/api/v1/goals", headers=auth_headers).json()) == 1
    assert client.delete(f"/api/v1/goals/{goal_id}", headers=auth_headers).status_code == 204


def test_reminder_crud(client, auth_headers):
    created = client.post(
        "/api/v1/reminders",
        headers=auth_headers,
        json={"label": "Weigh in", "cadence": "weekly:mon", "channel": "email"},
    )
    assert created.status_code == 201
    reminder_id = created.json()["id"]

    toggled = client.put(
        f"/api/v1/reminders/{reminder_id}", headers=auth_headers, json={"enabled": False}
    )
    assert toggled.json()["enabled"] is False
    assert client.delete(f"/api/v1/reminders/{reminder_id}", headers=auth_headers).status_code == 204


def test_cannot_access_other_users_goal(client, auth_headers):
    created = client.post(
        "/api/v1/goals",
        headers=auth_headers,
        json={"type": "body_fat", "label": "15%", "target_value": 15},
    ).json()

    # Second user
    client.post("/api/v1/auth/register", json={"email": "other@example.com", "password": "password123"})
    other = client.post(
        "/api/v1/auth/login", data={"username": "other@example.com", "password": "password123"}
    ).json()
    other_headers = {"Authorization": f"Bearer {other['access_token']}"}

    resp = client.put(
        f"/api/v1/goals/{created['id']}", headers=other_headers, json={"achieved": True}
    )
    assert resp.status_code == 404
