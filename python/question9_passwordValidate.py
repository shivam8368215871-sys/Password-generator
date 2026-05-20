def validate(password):
    if len(password) < 8:
        return False
    if not any(char.isupper() for char in password):
        return False
    if not any(char.islower() for char in password):
        return False
    if not any(char.isdigit() for char in password):
        return False
    return True

if __name__ == "__main__":
    password = input("Enter a password: ")
    if validate(password):
        print("Password is valid.")
    else:
        print("Password is invalid.")