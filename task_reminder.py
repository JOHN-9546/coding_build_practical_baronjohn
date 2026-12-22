tasks = []

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Mark task as completed")
    print("4. Quit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        title = input("Enter task title: ").strip()
        if not title:
            print("Task cannot be empty.")
            continue
        tasks.append({"title": title, "done": False})
        print("Task added.")
    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        else:
            for i, task in enumerate(tasks, start=1):
                status = "✓" if task["done"] else " "
                print(f"{i}. [{status}] {task['title']}")
    elif choice == "3":
        if not tasks:
            print("No tasks to complete.")
            continue
        try:
            num = int(input("Enter task number to mark complete: "))
            if 1 <= num <= len(tasks):
                tasks[num - 1]["done"] = True
                print("Task marked as completed.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1-4.")
