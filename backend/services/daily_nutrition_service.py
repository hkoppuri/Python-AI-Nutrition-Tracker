from datetime import date

from backend.models.daily_nutrition import DailyNutrition
from backend.models.nutrition_profile import NutritionProfile
from backend.services.meal_service import get_meals


def calculate_daily_nutrition(
    target_date: date
) -> DailyNutrition:

    meals = []

    for meal in get_meals():
        if meal.logged_date == target_date:
            meals.append(meal)

    totals = {}
    coverage = {}

    for name in NutritionProfile.model_fields:
        totals[name] = None
        coverage[name] = 0

    for meal in meals:

        nutrients = meal.nutrition.model_dump()

        for name, amount in nutrients.items():

            if amount is not None:

                if totals[name] is None:
                    totals[name] = 0.0

                totals[name] += amount
                coverage[name] += 1

    total_grams = sum(meal.grams for meal in meals)

    return DailyNutrition(
        logged_date=target_date,
        meal_count=len(meals),
        total_grams=total_grams,
        totals=NutritionProfile(**totals),
        meals=meals,
        nutrient_coverage=coverage
    )