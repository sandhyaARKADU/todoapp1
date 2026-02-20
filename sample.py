# Data Structures Todo Application (Class Version)

class TodoApp:

    def __init__(self):
        # List - storing tasks
        self.tasks = []

        # Tuple - fixed categories
        self.categories = ("Work", "Personal", "Study")

        # Dictionary - user details
        self.user = {
            "name": "Sandhya",
            "role": "software developer"
        }

        # Keywords for category detection
        self.category_keywords = {
            "Work": ["work", "meeting", "project", "report", "deadline", "presentation"],
            "Personal": ["home", "grocery", "family", "friend", "hobby", "exercise"],
            "Study": ["assignment", "homework", "study", "class", "exam", "lecture"]
        }

    # Detect Category
    def detect_category(self, task):
        task_lower = task.lower()

        for category, keywords in self.category_keywords.items():
            for keyword in keywords:
                if keyword in task_lower:
                    return category

        return "Personal"

    # Add Task
    def add_task(self):
        task = input("Enter task: ")
        category = self.detect_category(task)

        self.tasks.append({
            "task": task,
            "category": category
        })

        print("\nTask added successfully!")
        print(f"Task: {task}")
        print(f"Detected Category: {category}\n")

    # View Tasks
    def view_tasks(self):
        if len(self.tasks) == 0:
            print("No tasks available.\n")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. {task['task']} (Category: {task['category']})")
            print()

    # Delete Task
    def delete_task(self):
        self.view_tasks()

        if len(self.tasks) == 0:
            return

        try:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(self.tasks):
                removed = self.tasks.pop(num - 1)
                print(f"Removed: {removed['task']} (Category: {removed['category']})\n")
            else:
                print("Invalid number!\n")
        except ValueError:
            print("Please enter a valid number!\n")

    # View Categories
    def view_categories(self):
        print("\nAvailable Categories:")
        for cat in self.categories:
            print(cat)
        print()

    # Find Task Category
    def find_task_category(self):
        if len(self.tasks) == 0:
            print("No tasks available.\n")
            return

        task_name = input("Enter task name to find category: ").lower()
        found = False

        for task in self.tasks:
            if task_name in task['task'].lower():
                print(f"\nTask: {task['task']}")
                print(f"Category: {task['category']}\n")
                found = True

        if not found:
            print(f"\nTask '{task_name}' not found.\n")



app = TodoApp()

# Main Loop
while True:
    print("===== Data Structures Todo App =====")
    print(f"User: {app.user['name']} | Role: {app.user['role']}")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. View Categories")
    print("5. Find Task Category")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        app.add_task()
    elif choice == "2":
        app.view_tasks()
    elif choice == "3":
        app.delete_task()
    elif choice == "4":
        app.view_categories()
    elif choice == "5":
        app.find_task_category()
    elif choice == "6":
        print("Exiting application...")
        break
    else:
        print("Invalid choice! Try again.\n")
