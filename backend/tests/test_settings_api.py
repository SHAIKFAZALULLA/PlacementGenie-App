from fastapi.testclient import TestClient


def _register_and_login(client: TestClient) -> str:
    payload = {
        "email": "settings@example.com",
        "password": "StrongPassword123",
        "full_name": "Settings Student",
    }
    assert client.post("/api/v1/auth/register", json=payload).status_code == 201
    response = client.post("/api/v1/auth/login", json={"email": payload["email"], "password": payload["password"]})
    assert response.status_code == 200
    return response.json()["access_token"]


def test_update_current_user_name(client: TestClient) -> None:
    token = _register_and_login(client)
    response = client.patch(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"},
        json={"full_name": "Updated Student"},
    )
    assert response.status_code == 200
    assert response.json()["full_name"] == "Updated Student"


def test_update_profile_creates_and_returns_profile(client: TestClient) -> None:
    token = _register_and_login(client)
    response = client.patch(
        "/api/v1/profile",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "headline": "Backend Developer",
            "location": "Hyderabad",
            "college": "Example University",
            "graduation_year": 2027,
            "bio": "Student developer",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["headline"] == "Backend Developer"
    assert data["location"] == "Hyderabad"
    assert data["graduation_year"] == 2027


def test_update_profile_rejects_unauthenticated_request(client: TestClient) -> None:
    response = client.patch("/api/v1/profile", json={"headline": "Developer"})
    assert response.status_code == 401
