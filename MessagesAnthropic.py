# Proceso interno del método create del atributo messages: client.messages.create(...) 
import requests, os

r = requests.post(
    "https://api.anthropic.com/v1/messages",
    headers={
        "x-api-key": os.environ["ANTHROPIC_API_KEY"],
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    },
    json={
        "model": "claude-sonnet-...",
        "max_tokens": 1000,
        "system": "Eres conciso.",
        "messages": [{"role": "user", "content": "Hola"}],
    },
)
data = r.json()
print(data["content"][0]["text"])