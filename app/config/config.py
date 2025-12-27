from dotenv import load_dotenv
import os

load_dotenv()


class Config:
    HF_TOKEN: str = os.getenv("HF_TOKEN")
    OPENAI_TOKEN: str = os.getenv("OPENAI_TOKEN")
    DEBUG: bool = os.getenv("DEBUG", "False") == "True"
    PORT: int = int(os.getenv("PORT", 8000))


config = Config()
