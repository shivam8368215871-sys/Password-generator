def validate_login(username, password):

    if len(password) > 8 and any(char.isupper() for char in password) and any(char.islower() for char in password) and any(char.isdigit() for char in password):
        return True
    else:
        return False
    
    
if __name__ == "__main__":
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    
    if validate_login(username, password):
        print("Login successful!")
    else:
        print("Login failed. Please check your username and password.")