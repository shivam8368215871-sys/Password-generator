import random

def play_game():
    score = 0
    draw = 0
    loss = 0

    choices = ["rock", "paper", "scissors"]

    while True:
        user_choice = input("Enter your choice (rock/paper/scissors) or 'quit': ").lower()

        if user_choice == "quit":
            print("Game Over!")
            break

        if user_choice not in choices:
            print("Invalid choice! Try again.\n")
            continue

        
        computer_choice = random.choice(choices)

        print(f"Computer chose: {computer_choice}")

        
        if user_choice == computer_choice:
            print("It's a draw!")
            draw += 1

        elif (
            (user_choice == "rock" and computer_choice == "scissors") or
            (user_choice == "paper" and computer_choice == "rock") or
            (user_choice == "scissors" and computer_choice == "paper")
        ):
            print("You win!")
            score += 1

        else:
            print("You lose!")
            loss += 1

        
        print("\nScoreboard:")
        print(f"Wins: {score}")
        print(f"Losses: {loss}")
        print(f"Draws: {draw}")
        print("-" * 30)


play_game()