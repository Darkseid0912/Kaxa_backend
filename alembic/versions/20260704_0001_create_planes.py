"""create planes

Revision ID: 20260704_0001
Revises:
Create Date: 2026-07-04
"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

revision: str = "20260704_0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "planes",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("nombre", sa.String(length=50), nullable=False),
        sa.Column("precio_mxn", sa.Numeric(10, 2), nullable=False),
        sa.Column("limite_facturas_mes", sa.Integer(), nullable=True),
        sa.Column("limite_usuarios", sa.Integer(), nullable=True),
        sa.Column("activo", sa.Boolean(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("nombre"),
        mysql_charset="utf8mb4",
        mysql_collate="utf8mb4_unicode_ci",
        mysql_engine="InnoDB",
    )

    plans_table = sa.table(
        "planes",
        sa.column("id", sa.String),
        sa.column("nombre", sa.String),
        sa.column("precio_mxn", sa.Numeric),
        sa.column("limite_facturas_mes", sa.Integer),
        sa.column("limite_usuarios", sa.Integer),
        sa.column("activo", sa.Boolean),
    )
    op.bulk_insert(
        plans_table,
        [
            {
                "id": "11111111-1111-4111-8111-111111111111",
                "nombre": "Basico",
                "precio_mxn": 299.00,
                "limite_facturas_mes": 0,
                "limite_usuarios": 2,
                "activo": True,
            },
            {
                "id": "22222222-2222-4222-8222-222222222222",
                "nombre": "Pro",
                "precio_mxn": 499.00,
                "limite_facturas_mes": 100,
                "limite_usuarios": 5,
                "activo": True,
            },
            {
                "id": "33333333-3333-4333-8333-333333333333",
                "nombre": "Pro+",
                "precio_mxn": 799.00,
                "limite_facturas_mes": None,
                "limite_usuarios": None,
                "activo": True,
            },
        ],
    )


def downgrade() -> None:
    op.drop_table("planes")
