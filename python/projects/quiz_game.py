# Quiz Game
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["London", "Berlin", "Paris", "Madrid"],
        "correct": 2
    },
    {
        "question": "Which planet is closest to the Sun?",
        "options": ["Venus", "Mercury", "Earth", "Mars"],
        "correct": 1
    },
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "correct": 1
    },
    {
        "question": "Which ocean is the largest?",
        "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
        "correct": 3
    }
]

score = 0

for i, q in enumerate(questions, 1):
    print(f"\nQuestion {i}: {q['question']}")
    for j, option in enumerate(q['options'], 1):
        print(f"  {j}. {option}")
    
    while True:
        try:
            answer = int(input("Enter your answer (1-4): "))
            if 1 <= answer <= 4:
                break
            print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Please enter a valid number.")
    
    if answer == q['correct']:
        print("✓ Correct!")
        score += 1
    else:
        print(f"✗ Wrong! The correct answer was {q['correct']}.")

print(f"\n--- Game Over ---")
print(f"Your score: {score}/{len(questions)}")