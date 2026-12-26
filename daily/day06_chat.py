
from studybuddy.chat import chat, SYSTEM_MESSAGE

history = [SYSTEM_MESSAGE]

print("StudyBuddy: Hello! I am your study helper.")
print("Type 'exit' to stop the chat.")

while True:
    user_text = input("\nYou: ")

    if user_text.lower() in {"quit", "exit"}:
        print("StudyBuddy: Keep learning. Best of luck!")
        break

    reply, history = chat(history, user_text)

    print("\nStudyBuddy:", reply)
