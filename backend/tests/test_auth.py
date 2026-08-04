"""Auth flow tests (WBS 1.1.1)."""


def test_register_creates_user_with_profile(client):
    resp = client.post(
        "/api/v1/auth/register",
        json={"email": "a@example.com", "password": "password123", "display_name": "Ada"},
    )
    assert resp.status_code == 201
    body = resp.json()
    assert body["email"] == "a@example.com"
    assert body["is_verified"] is False
    assert body["profile"]["display_name"] == "Ada"


def test_register_duplicate_email_conflicts(client):
    payload = {"email": "dupe@example.com", "password": "password123"}
    assert client.post("/api/v1/auth/register", json=payload).status_code == 201
    assert client.post("/api/v1/auth/register", json=payload).status_code == 409


def test_login_returns_token_pair(client):
    client.post(
        "/api/v1/auth/register",
        json={"email": "b@example.com", "password": "password123"},
    )
    resp = client.post(
        "/api/v1/auth/login", data={"username": "b@example.com", "password": "password123"}
    )
    assert resp.status_code == 200
    tokens = resp.json()
    assert tokens["access_token"] and tokens["refresh_token"]
    assert tokens["token_type"] == "bearer"


def test_login_wrong_password_rejected(client):
    client.post(
        "/api/v1/auth/register",
        json={"email": "c@example.com", "password": "password123"},
    )
    resp = client.post(
        "/api/v1/auth/login", data={"username": "c@example.com", "password": "wrong"}
    )
    assert resp.status_code == 401


def test_refresh_issues_new_access_token(client):
    client.post(
        "/api/v1/auth/register",
        json={"email": "d@example.com", "password": "password123"},
    )
    login = client.post(
        "/api/v1/auth/login", data={"username": "d@example.com", "password": "password123"}
    ).json()
    resp = client.post("/api/v1/auth/refresh", json={"refresh_token": login["refresh_token"]})
    assert resp.status_code == 200
    assert resp.json()["access_token"]


def test_me_requires_auth(client):
    assert client.get("/api/v1/users/me").status_code == 401


def test_me_returns_current_user(client, auth_headers):
    resp = client.get("/api/v1/users/me", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["email"] == "tester@example.com"
