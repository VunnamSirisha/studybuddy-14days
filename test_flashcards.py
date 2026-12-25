
from studybuddy.chains import make_flashcards

topic = input("Enter your topic: ")

result = make_flashcards(topic)

print("\nSTUDYBUDDY FLASHCARDS")
print("Topic:", result.topic)

for i, card in enumerate(result.cards, start=1):
    print(f"\nFlashcard {i}")
    print("Q:", card.question)
    print("A:", card.answer)
