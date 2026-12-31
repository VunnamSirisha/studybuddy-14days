
from studybuddy.rag import rag_chain

questions = [
    "What is machine learning?",
    "What is supervised learning?",
    "What is unsupervised learning?",
    "What is deep learning?",
    "What is a neural network?",
    "What is the history of dinosaurs?",
    "Who won the FIFA World Cup in 1950?"
]

for i, question in enumerate(questions, 1):
    print("\n" + "=" * 60)
    print(f"QUESTION {i}: {question}")
    print("=" * 60)

    answer = rag_chain.invoke(question)

    print("ANSWER:")
    print(answer)
