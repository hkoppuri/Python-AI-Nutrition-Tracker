from pydantic import BaseModel


class NutritionProfile(BaseModel):

    # Energy and macronutrients (8)
    calories: float | None = None
    protein: float | None = None
    carbohydrates: float | None = None
    total_fat: float | None = None
    fiber: float | None = None
    total_sugar: float | None = None
    added_sugar: float | None = None
    net_carbs: float | None = None

    # Fats and cholesterol (7)
    saturated_fat: float | None = None
    trans_fat: float | None = None
    monounsaturated_fat: float | None = None
    polyunsaturated_fat: float | None = None
    omega_3: float | None = None
    omega_6: float | None = None
    cholesterol: float | None = None

    # Vitamins (13)
    vitamin_a: float | None = None
    vitamin_b1: float | None = None
    vitamin_b2: float | None = None
    vitamin_b3: float | None = None
    vitamin_b5: float | None = None
    vitamin_b6: float | None = None
    vitamin_b7: float | None = None
    vitamin_b9: float | None = None
    vitamin_b12: float | None = None
    vitamin_c: float | None = None
    vitamin_d: float | None = None
    vitamin_e: float | None = None
    vitamin_k: float | None = None

    # Minerals (12)
    calcium: float | None = None
    iron: float | None = None
    magnesium: float | None = None
    phosphorus: float | None = None
    potassium: float | None = None
    sodium: float | None = None
    zinc: float | None = None
    copper: float | None = None
    manganese: float | None = None
    selenium: float | None = None
    iodine: float | None = None
    chromium: float | None = None