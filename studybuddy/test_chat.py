
from studybuddy.chat import chat, SYSTEM_MESSAGE

# Start conversation with system message
history = [SYSTEM_MESSAGE]

print("\n===== STUDYBUDDY DAY 6: CHAT WITH MEMORY =====")
print("Type 'exit' to stop.\n")

while True:
    user_text = input("You: ")

    if user_text.lower() == "exit":
        print("StudyBuddy: Happy learning! Bye!")
        break

    reply, history = chat(history, user_text)

    print("StudyBuddy:", reply)
