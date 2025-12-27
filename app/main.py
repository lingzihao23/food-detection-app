from fastapi import FastAPI
from app.routers import food_router
from app.config import config

app = FastAPI(title="Food Detection API", debug=config.Config.DEBUG)
app.include_router(food_router.router, prefix="/food", tags=["food"])

@app.get("/")
def root():
    return {"message": "Welcome to Food Detection API"}