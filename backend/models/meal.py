from pydantic import BaseModel, Field
from enum import Enum
from datetime import date
from backend.models.nutrition_profile import NutritionProfile

class MealType(str, Enum):
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"


class MealRequest(BaseModel):
    fdc_id: int = Field(gt=0)
    grams: float = Field(gt=0, allow_inf_nan=False)
    meal_type: MealType


class MealEntry(BaseModel):
    id: str
    fdc_id: int
    food_name: str
    grams: float
    meal_type: MealType
    logged_date: date
    nutrition: NutritionProfile