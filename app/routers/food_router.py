from typing import Annotated

from fastapi import File, APIRouter, UploadFile
from app.services import food_detection_service

router = APIRouter()

@router.post("/interpret-food")
def interpretFood(file: UploadFile = File(...)):
    return {"result": food_detection_service.interpretFoodImage(file)}
