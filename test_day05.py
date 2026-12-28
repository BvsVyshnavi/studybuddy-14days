from studybuddy.chains import make_flashcards, make_quiz

# Generate flashcards
print("\n===== FLASHCARDS =====")

flashcards = make_flashcards("Python Functions")

for card in flashcards.cards:
    print("Q:", card.question)
    print("A:", card.answer)
    print()

# Generate quiz
print("\n===== QUIZ =====")

quiz = make_quiz("Python Functions")

score = 0

for i, question in enumerate(quiz.questions, 1):
    print(f"\nQ{i}. {question.question}")

    for j, option in enumerate(question.options):
        print(f"{j + 1}. {option}")

    answer = int(input("Enter your answer (1-4): "))

    if answer - 1 == question.correct_index:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print(f"\nYour score: {score}/3")