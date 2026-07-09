import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_production_rejects_default_secret() -> None:
    with pytest.raises(ValidationError):
        Settings(
            environment="production",
            secret_key="development-only-secret-key-change-before-production",  # noqa: S106
            public_api_key="production-public-api-key-with-enough-length",  # noqa: S106
            db_host="localhost",
            db_user="kaxa_user",
            db_password="real-password",  # noqa: S106
            db_name="kaxa",
        )


def test_production_rejects_default_database_url() -> None:
    with pytest.raises(ValidationError):
        Settings(
            environment="production",
            secret_key="production-secret-key-with-enough-length",  # noqa: S106
            public_api_key="production-public-api-key-with-enough-length",  # noqa: S106
            db_host="localhost",
            db_user="kaxa_user",
            db_password="replace-this-password",  # noqa: S106
            db_name="kaxa",
        )


def test_production_rejects_placeholder_values() -> None:
    with pytest.raises(ValidationError):
        Settings(
            environment="production",
            secret_key="replace-this-with-at-least-32-random-characters",  # noqa: S106
            public_api_key="replace-this-public-api-key-with-enough-length",  # noqa: S106
            db_host="localhost",
            db_user="kaxa_user",
            db_password="replace-this-password",  # noqa: S106
            db_name="kaxa",
        )


def test_production_rejects_default_public_api_key() -> None:
    with pytest.raises(ValidationError):
        Settings(
            environment="production",
            secret_key="production-secret-key-with-enough-length",  # noqa: S106
            public_api_key="development-only-public-api-key-change-before-production",  # noqa: S106
            db_host="localhost",
            db_user="kaxa_user",
            db_password="real-password",  # noqa: S106
            db_name="kaxa",
        )
