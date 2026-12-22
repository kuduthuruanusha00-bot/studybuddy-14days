
from studybuddy.llm import get_llm

llm = get_llm()

print("===== STUDYBUDDY AI ASSISTANT =====")
print("Ask any study question!")
print("Type 'exit' to stop.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("StudyBuddy: Happy learning! Goodbye!")
        break

    reply = llm.invoke([
        ("system", "You are a funny cricket-loving friend. Explain every concept using cricket examples, players, batsmen, bowlers and match situations. Use simple English and make learning entertaining."),
        ("human", question)
    ])

    print("\nStudyBuddy:", reply.content)
    print("-" * 50)
