todo_list = {}

def add_task(task):
    if task in todo_list:
        print(f"Task '{task}' already exists.")
    else:
        todo_list[task] = False
        print(f"Task '{task}' added.")

def display_tasks():
    if not todo_list:
        print("No tasks.")
        return
    for task, completed in todo_list.items():
        status = "✓" if completed else "○"
        print(f"[{status}] {task}")

def remove_task(task):
    if task in todo_list:
        del todo_list[task]
        print(f"Task '{task}' removed.")
    else:
        print(f"Task '{task}' not found.")

def complete_task(task):
    if task in todo_list:
        todo_list[task] = True
        print(f"Task '{task}' marked as complete.")
    else:
        print(f"Task '{task}' not found.")


while True:

    print("\n--- To-Do List ---")
    print("1. Add Task")
    print("2. Display Tasks")
    print("3. Remove Task")
    print("4. Complete Task")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == '1':
        task = input("Enter task: ")
        add_task(task)
    elif choice == '2':
        display_tasks()
    elif choice == '3':
        task = input("Enter task to remove: ")
        remove_task(task)
    elif choice == '4':
        task = input("Enter task to complete: ")
        complete_task(task)
    elif choice == '5':
        print("Goodbye!")
        break
    else:
        print("Invalid option. Please choose a number between 1 and 5.")