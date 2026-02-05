import sys
from src.services.task_manager import TaskManager, TodoError

class TodoCLI:
    def __init__(self):
        self.manager = TaskManager()

    def display_menu(self):
        print("\n--- Phase I Todo App ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Toggle Task Status")
        print("4. Delete Task")
        print("5. Exit")
        print("------------------------")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Select an option (1-5): ").strip()

            if choice == "1":
                self.list_tasks()
            elif choice == "2":
                self.add_task()
            elif choice == "3":
                self.toggle_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                print("Goodbye!")
                sys.exit(0)
            else:
                print("Error: Invalid choice. Please enter 1-5.")

    def list_tasks(self):
        tasks = self.manager.list_tasks()
        if not tasks:
            print("\nNo tasks found.")
            return

        print("\n--- Your Tasks ---")
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            print(f"{task.id}. {status} {task.title}")

    def add_task(self):
        title = input("Enter task title: ").strip()
        try:
            task = self.manager.add_task(title)
            print(f"Task added successfully (ID: {task.id}).")
        except TodoError as e:
            print(f"Error: {e}")

    def toggle_task(self):
        try:
            val = input("Enter Task ID to toggle: ").strip()
            if not val: return
            task_id = int(val)
            self.manager.toggle_task(task_id)
            print(f"Task {task_id} updated.")
        except ValueError:
            print("Error: Please enter a valid numerical ID.")
        except TodoError as e:
            print(f"Error: {e}")

    def delete_task(self):
        try:
            val = input("Enter Task ID to delete: ").strip()
            if not val: return
            task_id = int(val)
            self.manager.delete_task(task_id)
            print(f"Task {task_id} deleted.")
        except ValueError:
            print("Error: Please enter a valid numerical ID.")
        except TodoError as e:
            print(f"Error: {e}")
