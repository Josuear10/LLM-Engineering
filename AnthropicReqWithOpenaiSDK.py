import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

messages = [
    {"role": "system", "content": "Eres un asistente conciso. Responde en español."},
    {"role": "user", "content": "Explícame en una frase qué es un LLM."},
]

anthropic = OpenAI(
    api_key=ANTHROPIC_API_KEY,
    base_url="https://api.anthropic.com/v1/",
)
resp = anthropic.chat.completions.create(model="claude-sonnet-5-5", messages=messages)
print(resp.choices[0].message.content)