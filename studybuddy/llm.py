from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(temperature=0.3):
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temperature,
        max_tokens=512
    )
    return llm


if __name__ == "__main__":

    llm = get_llm()

    reply = llm.invoke([
        ("system", "You are a patient teacher for absolute beginners."),
        ("human", "Explain what an LLM is in 3 short lines.")
    ])

    print("\nAI Reply:")
    print(reply.content)