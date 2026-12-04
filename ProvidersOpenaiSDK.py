#  El sdk de OpenAI permite conectarse a múltiples proveedores de LLMs (modelos de lenguaje) usando la misma interfaz.

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
XAI_API_KEY = os.getenv("XAI_API_KEY")
TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

messages = [
    {"role": "system", "content": ""},
    {"role": "user", "content": ""},
]


openai = OpenAI(
    api_key=OPENAI_API_KEY,
)
resp = openai.chat.completions.create(model="gpt-4o-mini", messages=messages)
print("OpenAI:", resp.choices[0].message.content)


anthropic = OpenAI(
    api_key=ANTHROPIC_API_KEY,
    base_url="https://api.anthropic.com/v1/",
)
resp = anthropic.chat.completions.create(model="claude-sonnet-5-5", messages=messages)
print("Anthropic:", resp.choices[0].message.content)


gemini = OpenAI(
    api_key=GOOGLE_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
resp = gemini.chat.completions.create(model="gemini-2.5-flash", messages=messages)
print("Gemini:", resp.choices[0].message.content)


deepseek = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com",
)
resp = deepseek.chat.completions.create(model="deepseek-chat", messages=messages)
print("DeepSeek:", resp.choices[0].message.content)


groq = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
)
resp = groq.chat.completions.create(model="llama-3.3-70b-versatile", messages=messages)
print("Groq:", resp.choices[0].message.content)


mistral = OpenAI(
    api_key=MISTRAL_API_KEY,
    base_url="https://api.mistral.ai/v1",
)
resp = mistral.chat.completions.create(model="mistral-small-latest", messages=messages)
print("Mistral:", resp.choices[0].message.content)


xai = OpenAI(
    api_key=XAI_API_KEY,
    base_url="https://api.x.ai/v1",
)
resp = xai.chat.completions.create(model="grok-3-mini", messages=messages)
print("xAI:", resp.choices[0].message.content)


together = OpenAI(
    api_key=TOGETHER_API_KEY,
    base_url="https://api.together.xyz/v1",
)
resp = together.chat.completions.create(model="meta-llama/Llama-3.3-70B-Instruct-Turbo", messages=messages)
print("Together:", resp.choices[0].message.content)


openrouter = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
)
resp = openrouter.chat.completions.create(model="openai/gpt-4o-mini", messages=messages)
print("OpenRouter:", resp.choices[0].message.content)


ollama = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1",
)
resp = ollama.chat.completions.create(model="llama3.2", messages=messages)
print("Ollama:", resp.choices[0].message.content)


lmstudio = OpenAI(
    api_key="lm-studio",
    base_url="http://localhost:1234/v1",
)
resp = lmstudio.chat.completions.create(model="nombre-del-modelo-cargado", messages=messages)
print("LM Studio:", resp.choices[0].message.content)


vllm = OpenAI(
    api_key="vllm",
    base_url="http://localhost:8000/v1",
)
resp = vllm.chat.completions.create(model="nombre-del-modelo-servido", messages=messages)
print("vLLM:", resp.choices[0].message.content)