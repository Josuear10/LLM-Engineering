import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True) #Carga variable de entorno desde .env

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY") #Almacena en una variable la clave de API de Anthropic.

#Inicializa el cliente de OpenAI con la clave de API y la URL base de Anthropic como parámetros.
anthropic = OpenAI( 
    api_key=ANTHROPIC_API_KEY,
    base_url="https://api.anthropic.com/v1/",
)

MODELO = "claude-sonnet-5-5"

# Array de memoria de la conversación. Se acumulan los inputs.
messages = [
    {"role": "system", "content": "Eres un asistente conciso. Responde en español."},
]

print("Chat con Claude. Escribe 'salir' para terminar o 'limpiar' para borrar la memoria.\n")

while True:
    try:
        texto = input("Tú: ").strip()
    except (EOFError, KeyboardInterrupt): #Error handling para Ctrl+D or Ctrl+C
        print("\nAdiós.")
        break

    if not texto:
        continue
    if texto.lower() in ("salir", "exit", "quit"):
        print("Adiós.")
        break
    if texto.lower() == "limpiar":
        del messages[1:]  # conserva solo el mensaje de sistema
        print("(Memoria borrada)\n")
        continue

    # 1. Guarda el input en el array de memoria de la conversación
    messages.append({"role": "user", "content": texto})

    try:
        # 2. Enviar todo el array de mensajes al modelo
        resp = anthropic.chat.completions.create(model=MODELO, messages=messages)
    except Exception as e:
        print(f"Error: {e}\n")
        messages.pop()  # quitar el input que falló para no dejar el historial inconsistente
        continue

    respuesta = resp.choices[0].message.content

    # 3. Guardar la respuesta del modelo en el array de memoria de la conversación
    messages.append({"role": "assistant", "content": respuesta})

    print(f"\nClaude: {respuesta}\n")