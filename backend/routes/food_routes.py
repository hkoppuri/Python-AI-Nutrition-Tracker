from fastapi import APIRouter, Query
from backend.models.food import Food
from backend.services.usda_service import search_food
from backend.services.nutrition_parser import parse_search_results

router = APIRouter(
    prefix="/foods",
    tags=["Foods"]
)


@router.get("/search", response_model=list[Food])
def search(
    query: str = Query(min_length=1),
    page_size: int = Query(default=10, ge=1, le=50)
):
    data = search_food(query, page_size)
    foods = parse_search_results(data)

    return foods