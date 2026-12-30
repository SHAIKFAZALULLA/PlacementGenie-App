from app.core.config import Settings


def test_frontend_origins_include_vercel_deployment_urls(monkeypatch) -> None:
    monkeypatch.setenv("VERCEL_PROJECT_PRODUCTION_URL", "placementgenie.vercel.app")
    monkeypatch.setenv("VERCEL_URL", "placementgenie-preview.vercel.app")
    settings = Settings(
        database_url="sqlite:///test.db",
        jwt_secret_key="test-secret",
        frontend_origins="http://localhost:5173",
    )

    assert settings.frontend_origin_list == [
        "http://localhost:5173",
        "https://placementgenie.vercel.app",
        "https://placementgenie-preview.vercel.app",
    ]
