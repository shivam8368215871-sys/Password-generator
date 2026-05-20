questions = ["What is the capital of France?" , 
             "Which planet is closest to the Sun?",
               "What is 2 + 2?", 
               "Which ocean is the largest?"]

options = [["London", "Berlin", "Paris", "Madrid"],
           ["Venus", "Mercury", "Earth", "Mars"],
           ["3", "4", "5", "6"],
           ["Atlantic", "Indian", "Arctic", "Pacific"]]

answers = [3, 2, 4, 4]

for i in range(len(questions)):
    print(f"\nQuestion {i+1}: {questions[i]}")
    for j in range(len(options[i])):
        print(f"  {j+1}. {options[i][j]}")
    
    while True:
        try:
            answer = int(input("Enter your answer (1-4): "))
            if 1 <= answer <= 4:
                break
            print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Please enter a valid number.")
    
    if answer == answers[i]:
        print("✓ Correct!")
    else:
        print(f"✗ Wrong! The correct answer was {answers[i]}.")

    