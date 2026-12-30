from pydantic import BaseModel, Field
from backend.models.nutrient import Nutrient


class Food(BaseModel):
    fdc_id: int
    description: str
    data_type: str
    nutrients: list[Nutrient] = Field(default_factory=list)