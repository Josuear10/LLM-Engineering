import os
import anthropic
import tiktoken
from dotenv import load_dotenv


# "o200k_base" es el vocabulario que usan los modelos recientes de OpenAI.
encoding = tiktoken.get_encoding("o200k_base")

def contar_tokens_aprox(texto: str) -> int:
    return len(encoding.encode(texto))

#Imprime cada token con su ID y el pedazo de texto que representa.
def mostrar_tokens(texto: str) -> None:
    tokens = encoding.encode(texto)
    print(f"Texto: {texto}")
    print(f"Número de tokens: {len(tokens)}")
    for token_id in tokens:
        # decode recibe una lista de IDs y devuelve el texto correspondiente
        print(f"{token_id:>7} = {encoding.decode([token_id])!r}")



# Parte 2: conteo de Claude 

MODELO = "claude-sonnet-5-5"
SYSTEM = "Eres un asistente conciso. Responde en español."


def crear_cliente() -> anthropic.Anthropic | None:
    """Crea el cliente de Anthropic leyendo la key del archivo .env."""
    load_dotenv(override=True)
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("No se encontró ANTHROPIC_API_KEY en el .env; se omite la parte 2.")
        return None
    return anthropic.Anthropic(api_key=api_key)


def comparar_con_claude(client: anthropic.Anthropic, texto: str) -> None:
    """Compara el conteo aproximado de tiktoken con el conteo exacto de Claude."""
    # count_tokens recibe lo mismo que messages.create, pero solo cuenta.
    conteo = client.messages.count_tokens(
        model=MODELO,
        messages=[{"role": "user", "content": texto}],
    )
    print(f"tiktoken (aprox): {contar_tokens_aprox(texto)} tokens")
    print(f"Claude (exacto):  {conteo.input_tokens} tokens")
    print("Nota: el conteo de Claude incluye algunos tokens extra por el formato del mensaje.")


def tokens_por_turno(client: anthropic.Anthropic) -> None:
    """Muestra cómo crecen los tokens de entrada al acumular la conversación."""
    conversacion = []
    turnos = [
        ("user", "Hola, me llamo Josué"),
        ("assistant", "¡Hola Josué! ¿En qué te puedo ayudar?"),
        ("user", "¿Cuál es mi nombre?"),
    ]

    for rol, contenido in turnos:
        # Igual que en el chat con memoria: cada mensaje se agrega al historial.
        conversacion.append({"role": rol, "content": contenido})

        # Solo contamos antes de los turnos del usuario, que es cuando
        # se haría la llamada al modelo con todo el historial.
        if rol == "user":
            n = client.messages.count_tokens(
                model=MODELO,
                system=SYSTEM,
                messages=conversacion,
            ).input_tokens
            print(f"{len(conversacion)} mensajes en el historial -> {n} tokens de entrada")


# Ejecución
if __name__ == "__main__":
    texto = "Hola, me llamo Josué y me gusta CR7"

    print("=== Parte 1: tokens con tiktoken (sin API key) ===\n")
    mostrar_tokens(texto)
    print()

    print("\n=== Parte 2: conteo exacto de Claude (con API key) ===\n")
    client = crear_cliente()
    if client:
        try:
            comparar_con_claude(client, texto)
            print()
            tokens_por_turno(client)
        except anthropic.APIError as e:
            # Errores comunes: key inválida, sin conexión o modelo mal escrito.
            print(f"Error al llamar a la API de Anthropic: {e}")
