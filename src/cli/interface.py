import os
from src.domain.todo_domain import TodoDomainAgent

class CLIAgentExpert:
    def __init__(self):
        self.domain = TodoDomainAgent()

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def display_menu(self):
        print("\n=== TODO IN-MEMORY APP ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Toggle Task Status (Complete/Incomplete)")
        print("4. Delete Task")
        print("5. Exit")
        print("==========================")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Select an option (1-5): ").strip()

            if choice == '1':
                self.list_tasks()
            elif choice == '2':
                self.add_task_prompt()
            elif choice == '3':
                self.toggle_task_prompt()
            elif choice == '4':
                self.delete_task_prompt()
            elif choice == '5':
                print("Goodbye!")
                break
            else:
                print("Invalid selection. Please try again.")

    def list_tasks(self):
        tasks = self.domain.get_all_todos()
        print("\n--- Current Tasks ---")
        if not tasks:
            print("No tasks found.")
        for t in tasks:
            status = "[X]" if t.completed else "[ ]"
            print(f"{t.id}. {status} {t.title}")
        print("--------------------")

    def add_task_prompt(self):
        title = input("Enter task title: ").strip()
        if not title:
            print("Error: Task title cannot be empty.")
            return
        task = self.domain.add_todo(title)
        print(f"Task '{task.title}' added with ID {task.id}.")

    def toggle_task_prompt(self):
        try:
            val = input("Enter Task ID to toggle: ").strip()
            if not val: return
            task_id = int(val)
            if self.domain.toggle_todo(task_id):
                print(f"Task {task_id} updated successfully.")
            else:
                print(f"Error: Task ID {task_id} not found.")
        except ValueError:
            print("Error: Please enter a valid numerical ID.")

    def delete_task_prompt(self):
        try:
            val = input("Enter Task ID to delete: ").strip()
            if not val: return
            task_id = int(val)
            if self.domain.delete_todo(task_id):
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Error: Task ID {task_id} not found.")
        except ValueError:
            print("Error: Please enter a valid numerical ID.")
