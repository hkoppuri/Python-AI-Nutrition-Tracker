from pydantic import BaseModel
from datetime import date

from backend.models.meal import MealEntry
from backend.models.nutrition_profile import NutritionProfile


class DailyNutrition(BaseModel):
    logged_date: date
    meal_count: int
    total_grams: float
    totals: NutritionProfile
    meals: list[MealEntry]
    nutrient_coverage: dict[str, int]