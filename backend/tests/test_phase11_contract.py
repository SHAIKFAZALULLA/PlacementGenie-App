from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_phase11_api_contract_is_registered() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200

    data = response.json()

    assert data["service"] == "placementgenie-api"
    assert data["status"] in {"ok", "degraded"}
    assert data["database"] in {"connected", "unavailable"}


def test_phase11_frontend_target_has_health_endpoint() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert "database" in response.json()