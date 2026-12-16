# Chat de voz: el usuario habla por el micrófono y el asistente responde en voz alta.
# Recorrido de cada mensaje: voz -> texto -> respuesta del modelo -> voz

import os
import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI

# ---------- Configuración ----------

load_dotenv(override=True)  # Carga las API keys guardadas en el archivo .env

# Detiene el programa si no existe la API key
if not os.getenv("OPENAI_API_KEY"):
    raise SystemExit("Falta OPENAI_API_KEY en el .env")

openai = OpenAI()  # Cliente con el que se hacen todas las llamadas a OpenAI

# Instrucciones que definen cómo se comporta el asistente
SYSTEM_MESSAGE = "Eres un asistente de voz amable. Responde siempre en español, en una o dos oraciones."


# ---------- Paso 1: voz a texto ----------

def escuchar(ruta_audio):
    # Abre el archivo de audio grabado; "rb" significa lectura en modo binario
    with open(ruta_audio, "rb") as archivo:
        # Llama al modelo de OpenAI que transcribe audio a texto; .text extrae solo el texto
        return openai.audio.transcriptions.create(model="gpt-4o-mini-transcribe", file=archivo).text


# ---------- Paso 2: generar la respuesta ----------

def pensar(history):
    # Conserva solo el rol y el contenido de cada mensaje; Gradio agrega otros campos que OpenAI no necesita
    mensajes = [{"role": h["role"], "content": h["content"]} for h in history]

    # Llama al modelo de chat, que lee la conversación completa y genera la respuesta en texto
    response = openai.chat.completions.create(
        model="gpt-6-luna",
        reasoning_effort="none",  # Responde sin razonamiento extendido, para reducir la espera
        messages=[{"role": "system", "content": SYSTEM_MESSAGE}] + mensajes,  # Instrucciones + conversación
    )
    return response.choices[0].message.content  # Extrae el texto de la respuesta


# ---------- Paso 3: texto a voz ----------

def hablar(texto):
    # Llama al modelo de OpenAI que convierte texto en voz; .content contiene el audio en formato MP3
    return openai.audio.speech.create(model="gpt-4o-mini-tts", voice="coral", input=texto).content


# ---------- Coordinación de los tres pasos ----------

# Gradio ejecuta esta función cada vez que termina una grabación
def chat(ruta_audio, history):
    # Transcribe la grabación y la agrega a la conversación como mensaje del usuario
    history = history + [{"role": "user", "content": escuchar(ruta_audio)}]

    # Genera la respuesta y la agrega a la conversación como mensaje del asistente
    respuesta = pensar(history)
    history = history + [{"role": "assistant", "content": respuesta}]

    # Devuelve tres valores: None (vacía el micrófono), la conversación actualizada y el audio de la respuesta
    return None, history, hablar(respuesta)


# ---------- Interfaz ----------

with gr.Blocks(title="Chat de voz") as ui:
    chatbot = gr.Chatbot(label="Conversación")  # Muestra la conversación escrita
    microfono = gr.Audio(sources=["microphone"], type="filepath", label="Graba tu mensaje")  # Graba la voz y entrega la ruta del archivo
    voz = gr.Audio(autoplay=True, interactive=False, label="Respuesta")  # Reproduce la respuesta automáticamente

    # Al detener la grabación se ejecuta chat:
    # inputs son los datos que recibe la función; outputs, los componentes que se actualizan con lo que devuelve
    microfono.stop_recording(chat, inputs=[microfono, chatbot], outputs=[microfono, chatbot, voz])

# Inicia la aplicación solo si este archivo se ejecuta directamente, no si se importa desde otro
if __name__ == "__main__":
    ui.launch(inbrowser=True)  # Inicia el servidor local y abre el navegador
