from fastapi import APIRouter
from datetime import date

from backend.models.daily_nutrition import DailyNutrition
from backend.services.daily_nutrition_service import (
    calculate_daily_nutrition
)


router = APIRouter(
    prefix="/nutrition",
    tags=["Nutrition"]
)


@router.get("/daily", response_model=DailyNutrition)
def daily_nutrition(target_date: date | None = None):

    if target_date is None:
        target_date = date.today()

    return calculate_daily_nutrition(target_date)