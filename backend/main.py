from fastapi import FastAPI
from backend.routes.food_routes import router as food_router
from backend.routes.meal_routes import router as meal_router
from backend.routes.nutrition_routes import router as nutrition_router

app = FastAPI(title="Python AI Nutrition Tracker")

app.include_router(food_router)
app.include_router(meal_router)
app.include_router(nutrition_router)

@app.get("/")
def home():
    return {"message": "Welcome to Python AI Nutrition Tracker"}

@app.get("/health")
def health():
    return {"status": "running"}

