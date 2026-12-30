from uuid import uuid4
from datetime import date

from backend.models.meal import MealRequest, MealEntry
from backend.services.usda_service import get_food
from backend.services.nutrition_parser import parse_food_details
from backend.services.nutrition_calculator import (
    extract_nutrition,
    calculate_serving
)


meal_log: list[MealEntry] = []


def log_meal(request: MealRequest) -> MealEntry:

    data = get_food(request.fdc_id)

    food = parse_food_details(data)

    nutrition = extract_nutrition(food)

    adjusted = calculate_serving(
        nutrition,
        request.grams
    )

    entry = MealEntry(
        id=str(uuid4()),
        fdc_id=food.fdc_id,
        food_name=food.description,
        grams=request.grams,
        meal_type=request.meal_type,
        logged_date=date.today(),
        nutrition=adjusted
    )

    meal_log.append(entry)

    return entry


def get_meals() -> list[MealEntry]:
    return meal_log