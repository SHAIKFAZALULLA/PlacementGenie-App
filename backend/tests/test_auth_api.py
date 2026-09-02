from fastapi.testclient import TestClient


def test_register_user(client: TestClient) -> None:
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "Student@Example.com",
            "password": "StrongPassword123",
            "full_name": "Test Student",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["email"] == "student@example.com"
    assert data["full_name"] == "Test Student"
    assert data["is_active"] is True
    assert "hashed_password" not in data


def test_duplicate_email_returns_conflict(
    client: TestClient,
) -> None:
    payload = {
        "email": "student@example.com",
        "password": "StrongPassword123",
        "full_name": "Test Student",
    }

    first_response = client.post(
        "/api/v1/auth/register",
        json=payload,
    )

    second_response = client.post(
        "/api/v1/auth/register",
        json=payload,
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409
    assert (
        second_response.json()["detail"]
        == "An account with this email already exists."
    )


def test_login_returns_bearer_token(
    client: TestClient,
) -> None:
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "student@example.com",
            "password": "StrongPassword123",
            "full_name": "Test Student",
        },
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "STUDENT@EXAMPLE.COM",
            "password": "StrongPassword123",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["token_type"] == "bearer"
    assert isinstance(data["access_token"], str)
    assert data["access_token"]


def test_login_with_wrong_password_returns_401(
    client: TestClient,
) -> None:
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "student@example.com",
            "password": "StrongPassword123",
            "full_name": "Test Student",
        },
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "student@example.com",
            "password": "WrongPassword123",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect email or password."


def test_login_with_unknown_email_returns_401(
    client: TestClient,
) -> None:
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "StrongPassword123",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect email or password."


def test_registration_rejects_short_password(
    client: TestClient,
) -> None:
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "student@example.com",
            "password": "short",
            "full_name": "Test Student",
        },
    )

    assert response.status_code == 422
