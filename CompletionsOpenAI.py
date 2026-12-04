#Proceso interno del método create del atributo completions: openai.chat.completions.create

import requests, os

r = requests.post(
    "https://api.openai.com/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
        "Content-Type": "application/json",
    },
    json={
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "Eres conciso."},
            {"role": "user", "content": "Hola"},
        ],
    },
)
data = r.json()
print(data["choices"][0]["message"]["content"])