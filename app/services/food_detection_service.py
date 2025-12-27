from app.agent import openai_agent
from app.client import hugging_face_client
from fastapi import UploadFile
import os

__all__ = ["openai_agent", "hugging_face_client"]

def interpretFoodImage(imageFile: UploadFile) -> dict:
    foodname: str

    imageInBytes = imageFile.file.read()
    filename = imageFile.filename  # e.g., "pizza.png"
    _, ext = os.path.splitext(filename)
    ext = ext.lower().lstrip(".")

    result = hugging_face_client.classify_food_bytes(imageInBytes, ext)
    if len(result) > 0:
        foodname = result[0]["label"]
    else:
        return {}

    return openai_agent.check_ingredients(foodname)
