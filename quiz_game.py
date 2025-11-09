import json
import random

# Load questions from JSON file
with open("cbse_english_quiz_questions.json", "r") as f:
    questions = json.load(f)

random.shuffle(questions)
score = 0

print("🎓 CBSE Grade X English Midterm Quiz 🎓\n")

for i, q in enumerate(questions, 1):
    print(f"Q{i}: {q['question']}")
    for idx, opt in enumerate(q['options']):
        print(f"  {idx + 1}. {opt}")
    while True:
        try:
            user_ans = int(input("Your answer (1-4): "))
            if 1 <= user_ans <= 4:
                break
            else:
                print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    if user_ans - 1 == q['answer']:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Incorrect. Correct answer: {q['options'][q['answer']]}\n")

# Final score
print("🎯 Quiz Completed!")
print(f"Your Score: {score}/{len(questions)}")
percentage = (score / len(questions)) * 100
print(f"Percentage: {percentage:.2f}%")

if percentage >= 90:
    print("🌟 Excellent! You're ready for the exam.")
elif percentage >= 75:
    print("👍 Good job! A little more revision will help.")
elif percentage >= 50:
    print("📘 Fair attempt. Focus on weak areas.")
else:
    print("📌 Needs improvement. Let's revise together!")