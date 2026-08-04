"""Profile CRUD tests (WBS 1.1.2)."""


def test_get_profile_defaults_to_metric(client, auth_headers):
    resp = client.get("/api/v1/profile", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["units"] == "metric"


def test_update_profile_persists_fields(client, auth_headers):
    resp = client.put(
        "/api/v1/profile",
        headers=auth_headers,
        json={
            "display_name": "Grace",
            "sex": "female",
            "height_cm": 170.5,
            "birth_date": "1990-01-01",
            "units": "imperial",
        },
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["display_name"] == "Grace"
    assert body["height_cm"] == 170.5
    assert body["units"] == "imperial"

    # Re-fetch to confirm persistence.
    again = client.get("/api/v1/profile", headers=auth_headers).json()
    assert again["birth_date"] == "1990-01-01"


def test_update_profile_rejects_bad_height(client, auth_headers):
    resp = client.put("/api/v1/profile", headers=auth_headers, json={"height_cm": -5})
    assert resp.status_code == 422


def test_profile_requires_auth(client):
    assert client.get("/api/v1/profile").status_code == 401
