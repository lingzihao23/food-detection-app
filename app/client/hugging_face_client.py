from app.config.config import config
from huggingface_hub import InferenceClient



_client = InferenceClient(
    provider="hf-inference",
    api_key=config.HF_TOKEN,
)

def classify_food_bytes(image_bytes: bytes, imageFormat: str):
    _client.headers ={"Content-Type": f"image/{imageFormat}"}
    return _client.image_classification(
        image=image_bytes,
        model="nateraw/food"
)