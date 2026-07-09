from collections.abc import Generator
from decimal import Decimal

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.dependencies.db import get_db
from app.db.base import Base
from app.main import app
from app.models.plan import Plan

engine = create_engine(
    "sqlite+pysqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base.metadata.create_all(bind=engine)


def seed_plans() -> None:
    with TestingSessionLocal() as db:
        db.query(Plan).delete()
        db.add_all(
            [
                Plan(
                    id="11111111-1111-4111-8111-111111111111",
                    nombre="Basico",
                    precio_mxn=Decimal("299.00"),
                    limite_facturas_mes=0,
                    limite_usuarios=2,
                    activo=True,
                ),
                Plan(
                    id="22222222-2222-4222-8222-222222222222",
                    nombre="Pro",
                    precio_mxn=Decimal("499.00"),
                    limite_facturas_mes=100,
                    limite_usuarios=5,
                    activo=True,
                ),
                Plan(
                    id="33333333-3333-4333-8333-333333333333",
                    nombre="Pro+",
                    precio_mxn=Decimal("799.00"),
                    limite_facturas_mes=None,
                    limite_usuarios=None,
                    activo=True,
                ),
                Plan(
                    id="44444444-4444-4444-8444-444444444444",
                    nombre="Inactivo",
                    precio_mxn=Decimal("999.00"),
                    limite_facturas_mes=None,
                    limite_usuarios=None,
                    activo=False,
                ),
            ]
        )
        db.commit()


def override_get_db() -> Generator[Session]:
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


client = TestClient(app)
app.dependency_overrides[get_db] = override_get_db
API_KEY_HEADERS = {"X-API-Key": "testing-public-api-key-with-enough-length"}


def test_list_plans_requires_api_key() -> None:
    response = client.get("/api/v1/plans")

    assert response.status_code == 401
    assert response.json() == {"detail": "API key required"}


def test_list_plans_rejects_invalid_api_key() -> None:
    response = client.get("/api/v1/plans", headers={"X-API-Key": "invalid"})

    assert response.status_code == 403
    assert response.json() == {"detail": "Invalid API key"}


def test_list_plans_returns_active_seed_plans() -> None:
    seed_plans()

    response = client.get("/api/v1/plans", headers=API_KEY_HEADERS)

    assert response.status_code == 200
    data = response.json()
    assert [plan["nombre"] for plan in data] == ["Basico", "Pro", "Pro+"]
    assert data[0]["precio_mxn"] == "299.00"
    assert data[0]["limite_facturas_mes"] == 0
    assert data[0]["limite_usuarios"] == 2
    assert data[2]["limite_facturas_mes"] is None
    assert data[2]["limite_usuarios"] is None
