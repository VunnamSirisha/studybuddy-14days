from studybuddy.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "Explain artificial intelligence in two lines."
)

print(response.content)