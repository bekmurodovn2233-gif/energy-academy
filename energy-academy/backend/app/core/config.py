"""Application configuration using Pydantic Settings v2."""

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_DEV_JWT_FALLBACK = "eea-dev-jwt-secret-key-please-override-in-production-environment"


class Settings(BaseSettings):
    """Centralized backend settings loaded from environment variables / .env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    APP_NAME: str = "ENERGY ENGINEERING ACADEMY API"
    APP_VERSION: str = "2.0.0"
    ENVIRONMENT: str = "development"  # development | staging | production

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://eea_user:eea_pass@localhost:5432/eea_db"
    TEST_DATABASE_URL: str = "postgresql+asyncpg://eea_user:eea_pass@localhost:5432/eea_test"

    # JWT Security
    JWT_SECRET_KEY: str = _DEV_JWT_FALLBACK
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Founder / Admin bootstrap (optional; seeded on startup if password is set)
    FOUNDER_USERNAME: str = "founder"
    FOUNDER_FULL_NAME: str = "Energy Academy Founder"
    FOUNDER_PASSWORD: str = ""

    # CORS
    CORS_ORIGINS: str = "http://localhost:5173,http://127.0.0.1:5173"

    # Optional AI & Scientific Research API Credentials
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.0-flash"
    OPENALEX_EMAIL: str = ""
    CORE_API_KEY: str = ""
    SEMANTIC_SCHOLAR_API_KEY: str = ""
    SERPAPI_API_KEY: str = ""

    @model_validator(mode="after")
    def validate_production_secret(self) -> "Settings":
        if self.ENVIRONMENT.lower() == "production" and (
            self.JWT_SECRET_KEY == _DEV_JWT_FALLBACK or len(self.JWT_SECRET_KEY.strip()) < 32
        ):
            raise ValueError(
                "JWT_SECRET_KEY must be overridden with a >=32-character secret in production."
            )
        return self

    @property
    def sync_database_url(self) -> str:
        """Return a synchronous psycopg v3 database URL for Alembic migrations."""
        url = self.DATABASE_URL
        if url.startswith("postgresql+asyncpg://"):
            return url.replace("postgresql+asyncpg://", "postgresql+psycopg://", 1)
        if url.startswith("postgresql://"):
            return url.replace("postgresql://", "postgresql+psycopg://", 1)
        return url

    @property
    def cors_origins_list(self) -> list[str]:
        """Parse comma-separated CORS_ORIGINS into a cleaned list."""
        return [
            origin.strip().rstrip("/")
            for origin in self.CORS_ORIGINS.split(",")
            if origin.strip().rstrip("/")
        ]

    @property
    def ai_mode(self) -> str:
        """Return active AI engine mode based on GEMINI_API_KEY presence."""
        return "gemini" if self.GEMINI_API_KEY.strip() else "deterministic"


settings = Settings()
