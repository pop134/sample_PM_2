"""Measurement CRUD + history tests (WBS 1.2)."""


def _create(client, headers, taken_on, **kw):
    payload = {"taken_on": taken_on, **kw}
    return client.post("/api/v1/measurements", headers=headers, json=payload)


def test_create_and_get_measurement(client, auth_headers):
    resp = _create(
        client, auth_headers, "2026-08-01", weight_kg=80.5, body_fat_pct=18,
        circumferences=[{"body_part": "waist", "value_cm": 85}],
    )
    assert resp.status_code == 201
    body = resp.json()
    assert body["weight_kg"] == 80.5
    assert body["circumferences"][0]["body_part"] == "waist"

    got = client.get(f"/api/v1/measurements/{body['id']}", headers=auth_headers)
    assert got.status_code == 200


def test_history_date_range_filter(client, auth_headers):
    _create(client, auth_headers, "2026-07-01", weight_kg=82)
    _create(client, auth_headers, "2026-08-01", weight_kg=81)
    _create(client, auth_headers, "2026-09-01", weight_kg=80)

    resp = client.get(
        "/api/v1/measurements",
        headers=auth_headers,
        params={"date_from": "2026-07-15", "date_to": "2026-08-15"},
    )
    assert resp.status_code == 200
    dates = [m["taken_on"] for m in resp.json()]
    assert dates == ["2026-08-01"]


def test_latest_measurement(client, auth_headers):
    _create(client, auth_headers, "2026-07-01", weight_kg=82)
    _create(client, auth_headers, "2026-08-01", weight_kg=79)
    resp = client.get("/api/v1/measurements/latest", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["taken_on"] == "2026-08-01"


def test_update_replaces_circumferences(client, auth_headers):
    created = _create(
        client, auth_headers, "2026-08-01", weight_kg=80,
        circumferences=[{"body_part": "waist", "value_cm": 85}],
    ).json()
    resp = client.put(
        f"/api/v1/measurements/{created['id']}",
        headers=auth_headers,
        json={"circumferences": [{"body_part": "chest", "value_cm": 100}]},
    )
    assert resp.status_code == 200
    parts = [c["body_part"] for c in resp.json()["circumferences"]]
    assert parts == ["chest"]


def test_delete_measurement(client, auth_headers):
    created = _create(client, auth_headers, "2026-08-01", weight_kg=80).json()
    assert client.delete(f"/api/v1/measurements/{created['id']}", headers=auth_headers).status_code == 204
    assert client.get(f"/api/v1/measurements/{created['id']}", headers=auth_headers).status_code == 404


def test_measurements_require_auth(client):
    assert client.get("/api/v1/measurements").status_code == 401
