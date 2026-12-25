from studybuddy.schemas import QuizQuestion

question = QuizQuestion(
    question="What is Python?",
    options=["Language", "Browser", "Database", "OS"],
    correct_index=0
)

print(question)