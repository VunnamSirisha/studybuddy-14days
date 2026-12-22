
from studybuddy.llm import get_llm

question = "Explain an LLM using a cricket example."

for temp in [0, 1]:

    llm = get_llm(temperature=temp)

    reply = llm.invoke([
        ("system", "You are a friendly cricket teacher."),
        ("human", question)
    ])

    print("\nTEMPERATURE:", temp)
    print(reply.content)
    print("-" * 50)
