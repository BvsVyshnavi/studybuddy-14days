
import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os

load_dotenv()

models = {
    "Groq Large": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    ),
    "Groq Small": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    ),
    "Ollama Local": ChatOllama(
        model="llama3.2",
        temperature=0
    )
}

prompts = [
    "What is an AI Agent? Explain simply.",
    "What is the difference between AI and Machine Learning?",
    "Explain how Python functions work with an example."
]

for name, model in models.items():
    print("\n==========", name, "==========")

    for prompt in prompts:
        start = time.time()

        response = model.invoke(prompt)

        elapsed = time.time() - start

        print("\nQUESTION:", prompt)
        print("ANSWER:", response.content)
        print("TIME:", round(elapsed, 2), "seconds")
        print("-" * 50)
