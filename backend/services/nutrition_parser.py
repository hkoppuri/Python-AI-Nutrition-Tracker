from backend.models.food import Food
from backend.models.nutrient import Nutrient

def parse_nutrient(data: dict) -> Nutrient:
    return Nutrient(
        nutrient_id=data["nutrientId"],
        name=data["nutrientName"],
        amount=data.get("value"),
        unit=data["unitName"]
    )
def parse_food(data: dict) -> Food:
    nutrients = []

    for item in data.get("foodNutrients", []):
        nutrient = parse_nutrient(item)
        nutrients.append(nutrient)

    return Food(
        fdc_id=data["fdcId"],
        description=data["description"],
        data_type=data["dataType"],
        nutrients=nutrients
    )

def parse_search_results(data: dict) -> list[Food]:
    foods = []

    for item in data.get("foods", []):
        food = parse_food(item)
        foods.append(food)

    return foods

def parse_food_details(data: dict) -> Food:
    nutrients = []

    for item in data.get("foodNutrients", []):
        info = item.get("nutrient", {})

        if not all(
            key in info for key in ["id", "name", "unitName"]
        ):
            continue

        nutrient = Nutrient(
            nutrient_id=info["id"],
            name=info["name"],
            amount=item.get("amount"),
            unit=info["unitName"]
        )

        nutrients.append(nutrient)

    return Food(
        fdc_id=data["fdcId"],
        description=data["description"],
        data_type=data["dataType"],
        nutrients=nutrients
    )