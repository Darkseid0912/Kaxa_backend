from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class PlanRead(BaseModel):
    id: str
    nombre: str
    precio_mxn: Decimal
    limite_facturas_mes: int | None
    limite_usuarios: int | None
    activo: bool

    model_config = ConfigDict(from_attributes=True)
