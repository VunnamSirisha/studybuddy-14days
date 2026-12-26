from studybuddy.chat import chat, SYSTEM_MESSAGE

history = [SYSTEM_MESSAGE]

print("StudyBuddy: Hello! I am your study helper.")
print("Type exit to stop.")

while True:
    user_text = input("\nYou: ")

    if user_text.lower() in {"exit", "quit"}:
        print("StudyBuddy: Happy learning!")
        break

    reply, history = chat(history, user_text)

    print("\nStudyBuddy:", reply)
