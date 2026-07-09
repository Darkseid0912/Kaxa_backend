import os

os.environ["ENVIRONMENT"] = "testing"
os.environ["SECRET_KEY"] = "testing-secret-key-with-enough-length"  # noqa: S105
os.environ["PUBLIC_API_KEY"] = "testing-public-api-key-with-enough-length"  # noqa: S105
os.environ["DB_HOST"] = "localhost"
os.environ["DB_PORT"] = "3306"
os.environ["DB_USER"] = "kaxa_user"
os.environ["DB_PASSWORD"] = "test-password"  # noqa: S105
os.environ["DB_NAME"] = "kaxa"
os.environ["ALLOWED_ORIGINS"] = "http://localhost:3000,http://localhost:5173"
