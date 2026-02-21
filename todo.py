tasks = []

def show_menu():
    print("To-Do List")
    print("[1. Add Task - 2. List Tasks - 3. Quit]")

while True:
    show_menu()
    choice = input("Choose an option (1-3): ")

    if choice == "1":
        new_task = input("Enter a new task: ")
        tasks.append(new_task)
        print("Task added.\n")
    elif choice == "2":
        if not tasks:
            print("No tasks.\n")
        else:
            print("Tasks:\n")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            print()
    elif choice == "3":
        print("Goodbye")
        break
    else:
        print("Invalid choice, try again.\n")
