from studybuddy.llm import get_llm

question = "Explain what an LLM is in 3 short lines."

system_messages = [
    "You are a patient teacher for beginners.",
    "You are a strict examiner. Give a precise and formal answer.",
    "You are a friendly person. Explain everything using cricket examples."
]

for message in system_messages:

    llm = get_llm()

    reply = llm.invoke([
        ("system", message),
        ("human", question)
    ])

    print("\nSYSTEM MESSAGE:", message)
    print("AI ANSWER:", reply.content)
    print("-" * 50)