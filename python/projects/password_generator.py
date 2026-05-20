import secrets
import random

while True:
    try:
        length = int(input("Enter the length of the password:\n"))
        if length <= 0:
            print("Please enter a number greater than 0.")
            continue
        break
    except (TypeError, ValueError):
        print("Please enter a valid integer.")

characters = input("Enter the letters, numbers, and symbols you want to include:\n")

if not characters:
    print("Error: Character pool cannot be empty.")
else:
    secure_string = ''.join(secrets.choice(characters) for _ in range(length))
    print(f"Your {length} digit long secure password: {secure_string}")
