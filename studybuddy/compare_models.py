
import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

prompts = [
    "Explain Artificial Intelligence in simple words.",
    "Explain Machine Learning in simple words.",
    "What is the difference between AI and ML?"
]

models = {
    "Groq Large": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=1
    ),
    "Ollama Local": ChatOllama(
        model="llama3.2",
        temperature=1
    )
}

for model_name, model in models.items():
    print("\n==========", model_name, "==========")

    for prompt in prompts:
        print("\nQuestion:", prompt)

        start = time.time()
        response = model.invoke(prompt)
        end = time.time()

        print("Answer:", response.content)
        print("Response Time:", round(end - start, 2), "seconds")
