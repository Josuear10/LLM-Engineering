from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-6-luna", reasoning_effort="none")
response = llm.invoke(tell_a_joke)

display(Markdown(response.content))

#LiteLLM
from litellm import completion
response = completion(model="openai/gpt-4.1", messages=tell_a_joke)
reply = response.choices[0].message.content
display(Markdown(reply))

print(f"Input tokens: {response.usage.prompt_tokens}")
print(f"Output tokens: {response.usage.completion_tokens}")
print(f"Total tokens: {response.usage.total_tokens}")
print(f"Total cost: {response._hidden_params["response_cost"]*100:.4f} cents")