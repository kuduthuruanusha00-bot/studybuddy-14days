
from studybuddy.chains import make_flashcards, make_quiz

if __name__ == "__main__":
    topic = input("Enter a topic: ")

    print("\n===== DAY 5: FLASHCARDS =====")
    flashcards = make_flashcards(topic)

    for i, card in enumerate(flashcards.cards, 1):
        print(f"\nQ{i}: {card.question}")
        print(f"A{i}: {card.answer}")

    print("\n===== DAY 5: QUIZ =====")
    questions = make_quiz(topic)
    score = 0

    for i, question in enumerate(questions, 1):
        print(f"\nQ{i}: {question.question}")

        for j, option in enumerate(question.options, 1):
            print(f"{j}. {option}")

        while True:
            try:
                answer = int(input("Your answer (1-4): "))
                if 1 <= answer <= 4:
                    break
                print("Please enter a number from 1 to 4.")
            except ValueError:
                print("Please enter a valid number.")

        if answer - 1 == question.correct_index:
            print("Correct! 🎉")
            score += 1
        else:
            print(
                "Wrong! Correct answer:",
                question.options[question.correct_index]
            )

    print(f"\n===== FINAL SCORE: {score}/3 =====")
