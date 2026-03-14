import requests
from config import GROQ_API_KEY, MODEL
from utils.prompt_builder import build_prompt


def analyze(symptoms):

    prompt = build_prompt(symptoms)

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(url, headers=headers, json=payload)

    data = response.json()

    if "choices" not in data:
        print("API Error:", data)
        return "DocHomie could not generate a response."

    return data["choices"][0]["message"]["content"]