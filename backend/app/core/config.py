from functools import lru_cache
import os

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "PlacementGenie API"
    app_env: str = "development"
    api_v1_prefix: str = "/api/v1"

    database_url: str
    frontend_origins: str = "http://localhost:5173"

    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    upload_directory: str = "storage/uploads"
    max_resume_size_mb: int = 5

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @property
    def frontend_origin_list(self) -> list[str]:
        origins = [
            origin.strip()
            for origin in self.frontend_origins.split(",")
            if origin.strip()
        ]
        for variable in ("VERCEL_PROJECT_PRODUCTION_URL", "VERCEL_URL"):
            host = os.getenv(variable, "").strip()
            if host:
                origin = host if "://" in host else f"https://{host}"
                if origin not in origins:
                    origins.append(origin)
        return origins

    @property
    def max_resume_size_bytes(self) -> int:
        return self.max_resume_size_mb * 1024 * 1024


@lru_cache
def get_settings() -> Settings:
    return Settings()
