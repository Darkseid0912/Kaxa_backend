from sqlalchemy.orm import Session

from app.models.plan import Plan
from app.repositories.plan_repository import PlanRepository


class PlanService:
    def __init__(self, db: Session) -> None:
        self.repository = PlanRepository(db)

    def list_available_plans(self) -> list[Plan]:
        return self.repository.list_active()
