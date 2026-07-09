from functools import cached_property
from typing import Literal
from urllib.parse import quote_plus

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Kaxa API"
    app_version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"
    environment: Literal["development", "testing", "production"] = "development"
    debug: bool = False
    secret_key: str = Field(
        default="development-only-secret-key-change-before-production",
        min_length=32,
    )
    public_api_key: str = Field(
        default="development-only-public-api-key-change-before-production",
        min_length=32,
    )
    access_token_expire_minutes: int = 30
    allowed_origins: str = "http://localhost:3000,http://localhost:5173"
    rate_limit_requests: int = 120
    rate_limit_window_seconds: int = 60
    max_request_body_bytes: int = 1_048_576
    db_host: str = "localhost"
    db_port: int = 3306
    db_user: str = "root"
    db_password: str = ""
    db_name: str = "kaxa"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    @model_validator(mode="after")
    def validate_production_settings(self) -> "Settings":
        if self.environment == "production" and (
            self.secret_key.startswith("development-only")
            or self.secret_key.startswith("replace-this")
        ):
            raise ValueError("SECRET_KEY must be changed before running in production")
        if self.environment == "production" and (
            self.public_api_key.startswith("development-only")
            or self.public_api_key.startswith("replace-this")
        ):
            raise ValueError("PUBLIC_API_KEY must be changed before running in production")
        if self.environment == "production" and self.db_password.startswith("replace-this"):
            raise ValueError("DB_PASSWORD must be changed before running in production")
        if self.environment == "production" and not self.db_name:
            raise ValueError("DB_NAME must be configured before running in production")
        if self.environment == "production" and not self.db_host:
            raise ValueError("DB_HOST must be configured before running in production")
        if self.environment == "production" and self.debug:
            raise ValueError("DEBUG must be false in production")
        if self.environment == "production" and "*" in self.cors_origins:
            raise ValueError("Wildcard CORS origins are not allowed in production")
        if self.access_token_expire_minutes <= 0:
            raise ValueError("ACCESS_TOKEN_EXPIRE_MINUTES must be greater than zero")
        if self.rate_limit_requests <= 0 or self.rate_limit_window_seconds <= 0:
            raise ValueError("Rate limit settings must be greater than zero")
        if self.max_request_body_bytes <= 0:
            raise ValueError("MAX_REQUEST_BODY_BYTES must be greater than zero")
        return self

    @cached_property
    def is_development(self) -> bool:
        return self.environment == "development"

    @cached_property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]

    @cached_property
    def database_url(self) -> str:
        password = f":{quote_plus(self.db_password)}" if self.db_password else ""
        return (
            f"mysql+pymysql://{quote_plus(self.db_user)}{password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}?charset=utf8mb4"
        )


settings = Settings()
