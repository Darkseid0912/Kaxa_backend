import uuid
from decimal import Decimal

from sqlalchemy import Boolean, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Plan(Base):
    __tablename__ = "planes"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nombre: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    precio_mxn: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    limite_facturas_mes: Mapped[int | None] = mapped_column(nullable=True)
    limite_usuarios: Mapped[int | None] = mapped_column(nullable=True)
    activo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
