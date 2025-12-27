import json

from openai import OpenAI
from app.config import config

client = OpenAI(api_key=config.Config.OPENAI_TOKEN,  base_url="https://openrouter.ai/api/v1")

def check_ingredients(food_name: str) ->dict:
    response = client.chat.completions.create(
        model="meta-llama/llama-3.2-3b-instruct:free",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a food nutrition agent.\n"
                    "Return ONLY valid JSON.\n"
                    "Do not include explanations.\n\n"
                    "Schema:\n"
                    "{\n"
                    '  "food": string,\n'
                    '  "ingredients": string[],\n'
                    '  "calories_kcal": number,\n'
                    '  "serving_size": string\n'
                    "}"
                )
            },
            {
                "role": "user",
                "content": food_name
            }
        ]
    )
    try:
        return json.loads(response.choices[0].message.content)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON", "raw_text": response.choices[0].message.content}
