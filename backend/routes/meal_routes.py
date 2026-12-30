from fastapi import APIRouter
from backend.models.meal import MealRequest, MealEntry
from backend.services.meal_service import log_meal, get_meals


router = APIRouter(
    prefix="/meals",
    tags=["Meals"]
)


@router.post("/", response_model=MealEntry)
def create_meal(request: MealRequest):
    return log_meal(request)


@router.get("/", response_model=list[MealEntry])
def list_meals():
    return get_meals()