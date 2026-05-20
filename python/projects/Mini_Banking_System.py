# mini banking System

acccounts = {}

def create_account(name,balance):
    if name in acccounts:
        print("Account already exists.")

    if balance < 0:
        print("Initial balance cannot be negative.")

    else:
        acccounts[name] = balance
        print("Account created successfully.")

def deposit(name,amount):
    if name not in acccounts:
        print("Account does not exist.")
    elif amount <= 0:
        print("Deposit amount must be positive.")
    else:
        acccounts[name] += amount
        print("Deposit successful.")


def withdraw(name,amount):
    if name not in acccounts:
        print("Account does not exist.")
    elif amount <= 0:
        print("Withdrawal amount must be positive.")
    elif acccounts[name] < amount:
        print("Insufficient funds.")
    else:
        acccounts[name] -= amount
        print("Withdrawal successful.")


def check_balance(name):
    if name not in acccounts:
        print("Account does not exist.")
    else:
        print(f"Balance for {name}: {acccounts[name]}")



if __name__ == "__main__":
    create_account("Alice", 1000)
    create_account("Bob", 500)

    deposit("Alice", 200)
    withdraw("Bob", 100)

    check_balance("Alice")
    check_balance("Bob")