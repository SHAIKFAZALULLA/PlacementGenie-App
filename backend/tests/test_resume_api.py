from io import BytesIO

from fastapi.testclient import TestClient


PDF = b"%PDF-1.7\n%test\n"


def register_and_login(client: TestClient) -> str:
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "resume.student@example.com",
            "password": "StrongPassword123",
            "full_name": "Resume Student",
        },
    )
    assert response.status_code == 201
    login = client.post(
        "/api/v1/auth/login",
        json={
            "email": "resume.student@example.com",
            "password": "StrongPassword123",
        },
    )
    assert login.status_code == 200
    return login.json()["access_token"]


def test_list_resumes_requires_authentication(client: TestClient) -> None:
    assert client.get("/api/v1/resumes").status_code == 401


def test_list_resumes_returns_empty_list_for_new_user(client: TestClient) -> None:
    token = register_and_login(client)
    response = client.get("/api/v1/resumes", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json() == []


def test_resume_text_requires_existing_resume(client: TestClient) -> None:
    token = register_and_login(client)
    response = client.get("/api/v1/resumes/999999/text", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 404


def test_resume_sections_requires_existing_resume(client: TestClient) -> None:
    token = register_and_login(client)
    response = client.get("/api/v1/resumes/999999/sections", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 404


def test_resume_skills_requires_existing_resume(client: TestClient) -> None:
    token = register_and_login(client)
    response = client.get("/api/v1/resumes/999999/skills", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 404


def test_structured_resume_requires_existing_resume(client: TestClient) -> None:
    token = register_and_login(client)
    response = client.get("/api/v1/resumes/999999/structured", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 404


def test_upload_rejects_unsupported_file_type(client: TestClient) -> None:
    token = register_and_login(client)
    response = client.post(
        "/api/v1/resumes/upload",
        headers={"Authorization": f"Bearer {token}"},
        files={"file": ("resume.txt", BytesIO(b"plain text"), "text/plain")},
    )
    assert response.status_code == 415


def test_upload_requires_authentication(client: TestClient) -> None:
    response = client.post(
        "/api/v1/resumes/upload",
        files={"file": ("resume.pdf", BytesIO(PDF), "application/pdf")},
    )
    assert response.status_code == 401
