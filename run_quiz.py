
from studybuddy.chains import make_quiz


topic = input("Enter quiz topic: ")

quiz = make_quiz(topic)

score = 0

print("\n===== STUDYBUDDY QUIZ =====")
print("Topic:", quiz.topic)

for i, question in enumerate(quiz.questions, start=1):

    print(f"\nQuestion {i}: {question.question}")

    for j, option in enumerate(question.options):
        print(f"{j + 1}. {option}")

    while True:
        try:
            answer = int(input("Enter your answer (1-4): "))

            if 1 <= answer <= 4:
                break

            print("Please enter a number from 1 to 4.")

        except ValueError:
            print("Please enter a valid number.")

    selected_index = answer - 1

    if selected_index == question.correct_index:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print(
            "Correct answer:",
            question.options[question.correct_index]
        )

print("\n===== QUIZ RESULT =====")
print("Your score:", score, "/", len(quiz.questions))

if score == len(quiz.questions):
    print("Excellent! Perfect score.")
elif score >= 2:
    print("Good job! Keep learning.")
else:
    print("Keep practising!")
