from backend.models.food import Food
from backend.models.nutrition_profile import NutritionProfile
from backend.services.nutrient_mapping import (
    NUTRIENT_MAPPING,
    NUTRIENT_UNITS
)


def extract_nutrition(food: Food) -> NutritionProfile:
    values = {}

    for nutrient in food.nutrients:

        if nutrient.nutrient_id in NUTRIENT_MAPPING:

            name = NUTRIENT_MAPPING[nutrient.nutrient_id]

            expected_unit = NUTRIENT_UNITS[name]

            if nutrient.unit.upper() == expected_unit:
                values[name] = nutrient.amount

    carbs = values.get("carbohydrates")
    fiber = values.get("fiber")

    if carbs is not None and fiber is not None:
        values["net_carbs"] = max(0, carbs - fiber)

    return NutritionProfile(**values)

def calculate_serving(
    nutrition: NutritionProfile,
    grams: float
) -> NutritionProfile:

    if grams <= 0:
        raise ValueError("Serving size must be positive")

    factor = grams / 100

    values = nutrition.model_dump()

    for name, amount in values.items():

        if amount is not None:
            values[name] = round(amount * factor, 4)

    return NutritionProfile(**values)