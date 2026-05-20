passwords = {}

def add_password(account, password):
    if account in passwords:
        print("Account already exists.")
    else:
        passwords[account] = password
        print("Password added successfully.")

def view_password(account):
    if account in passwords:
        print(f"Password for {account}: {passwords[account]}")
    else:
        print("Account does not exist.")

def delete_password(account):
    if account in passwords:
        del passwords[account]
        print("Password deleted successfully.")
    else:
        print("Account does not exist.")

if __name__ == "__main__":
    add_password("email", "email_password123")
    add_password("bank", "bank_password456")

    view_password("email")
    view_password("bank")

    delete_password("email")
    view_password("email")
   