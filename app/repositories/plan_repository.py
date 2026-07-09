from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.plan import Plan


class PlanRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_active(self) -> list[Plan]:
        statement = select(Plan).where(Plan.activo.is_(True)).order_by(Plan.precio_mxn)
        return list(self.db.scalars(statement).all())
