
import time
from langchain_ollama import ChatOllama

model = ChatOllama(model="llama3.2")

prompt = "What is generative AI? Explain in one line."

start = time.time()
answer = model.invoke(prompt).content
end = time.time()

print("Model: Llama 3.2")
print("Answer:", answer)
print("Time:", round(end - start, 2), "seconds")
