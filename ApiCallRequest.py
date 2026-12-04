import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Load environment variables from .env file
load_dotenv(override=True)   
clientApi = Anthropic()  

user_prompt = "" #Prompt
system_prompt = "" #Instructions for the model
messages = [
    {"role": "user", "content": user_prompt}
]

# Call the API with the specified model, system prompt, and user messages
response = clientApi.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=2048,
    system=system_prompt,
    messages=messages,
    tools=[],
)

#Print result
for block in response.content:
    if block.type == "text":
        print(block.text)