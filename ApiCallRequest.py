import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Carga variables de entorno desde un archivo .env
load_dotenv(override=True)   #Almacena la API key en os.environ["ANTHROPIC_API_KEY"]
clientApi = Anthropic() #Al instanciar la clase Anthropic, se puede pasar la API key como argumento o dejar que se obtenga de las variables de entorno.

#   def __init__(self, *, api_key=None, base_url=None, ...):
#       if api_key is None:                                  
#          api_key = os.environ.get("ANTHROPIC_API_KEY")    
#        self.api_key = api_key                               
#        ...

user_prompt = "" #Prompt
system_prompt = "" #Instrucciones para el modelo
messages = [
    {"role": "user", "content": user_prompt}
]

# Llamada a la API de Anthropic para generar una respuesta basada en el prompt del usuario y las instrucciones del sistema.
response = clientApi.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=2048,
    system=system_prompt,
    messages=messages,
    tools=[],
)

#Imprime respuesta del modelo
for block in response.content:
    if block.type == "text":
        print(block.text)