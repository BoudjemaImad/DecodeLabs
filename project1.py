my_tasks = []

def add_task():
    task = input("Enter task: ")
    my_tasks.append(task)
    print("Task added!")

def view_tasks():
    if my_tasks == []:
        print("No tasks yet!")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(my_tasks, 1):
            print(f"{i}. {task}")

def main():
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Quit")
        
        choice = input("Choose: ")
        
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("Invalid choice!")

main()