from pydantic import BaseModel


class Nutrient(BaseModel):
    nutrient_id: int
    name: str
    amount: float | None = None
    unit: str