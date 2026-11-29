"""The ONE place where configuration is read (Playbook CFG-01).

Why one place?  If every file reads the environment on its own, nobody knows which
settings exist.  Here every setting has a name, a type, and a default (or is required).
A missing or invalid required value stops the app at start-up with a clear message
(CFG-02), which is better than failing at 2 a.m.
"""

from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed settings. Values come from environment variables or from `app.env`."""

    # `app.env` is for the app only. Never commit it (CFG-04). Copy `app.env.example`.
    model_config = SettingsConfigDict(env_file="app.env", env_prefix="", extra="ignore")

    # --- application
    app_environment: str = "development"  # development | production
    app_base_path: str = ""  # set when the app sits behind a proxy prefix (ARC-12)
    app_timezone: str = "UTC"
    cors_allowed_origins: list[str] = []
    max_request_bytes: int = 5 * 1024 * 1024

    # --- database (a least-privilege role, not the admin: DB-02)
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "example"
    postgres_user: str = "app_user"
    postgres_password: SecretStr  # SecretStr hides the value if printed (CFG-09)

    # --- RAG document database (separate from authentication)
    rag_postgres_host: str = "localhost"
    rag_postgres_port: int = 5432
    rag_postgres_db: str = "example"
    rag_postgres_user: str = "app_user"
    rag_postgres_password: SecretStr | None = None

    # --- language model (provider-agnostic: switch provider by changing these three)
    llm_base_url: str
    llm_model: str
    llm_api_key: SecretStr
    llm_timeout_seconds: float = 30.0
    context_token_budget: int = 2000
    jwt_secret_key: SecretStr
    jwt_issuer: str = "fde-service"
    jwt_audience: str = "fde-n8n"
    jwt_algorithm: str = "HS256"

    @property
    def docs_enabled(self) -> bool:
        """Interactive API docs only in development (ARC-09)."""
        return self.app_environment == "development"


@lru_cache
def get_settings() -> Settings:
    """Build the settings once and reuse them."""
    return Settings()  # pyright: ignore[reportCallIssue]
