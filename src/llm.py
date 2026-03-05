import requests
from src.config import OLLAMA_BASE_URL, MODEL_NAME, TEMPERATURE, TOP_P


def generate_text(prompt: str) -> str:
    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": TEMPERATURE,
                "top_p": TOP_P
            }
        },
        timeout=600
    )

    response.raise_for_status()
    return response.json()["response"]