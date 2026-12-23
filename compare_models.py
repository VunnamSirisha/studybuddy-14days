
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

prompts = [
    "What is generative AI? Explain in simple words with one example.",

    "Write a Python program to check whether a number is even or odd. Explain the logic in two lines.",

    "A student has 5 subjects and scores 80, 75, 90, 85 and 70. Calculate the average and explain the result."
]

models = {
    "Large Groq": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    ),

    "Small Groq": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    ),

    "Local Ollama": ChatOllama(
        model="llama3.2",
        temperature=0
    )
}

for name, model in models.items():

    print("\n==============================")
    print("MODEL:", name)
    print("==============================")

    for i, prompt in enumerate(prompts, 1):

        try:
            start = time.perf_counter()

            response = model.invoke(prompt)

            elapsed = time.perf_counter() - start

            print("\nPrompt:", i)
            print("Question:", prompt)
            print("Time:", round(elapsed, 2), "seconds")
            print("Answer:", response.content)

        except Exception as error:
            print("\nPrompt:", i)
            print("Error:", error)
