from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies.api_key import require_api_key
from app.api.dependencies.db import get_db
from app.schemas.plan import PlanRead
from app.services.plan_service import PlanService

router = APIRouter()


@router.get("", response_model=list[PlanRead], dependencies=[Depends(require_api_key)])
async def list_plans(db: Annotated[Session, Depends(get_db)]) -> list[PlanRead]:
    return PlanService(db).list_available_plans()
