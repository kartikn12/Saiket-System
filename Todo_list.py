class Task:
    def __init__(self, task_id, description):
        self.task_id = task_id
        self.description = description
        self.completed = False

    def mark_complete(self):
        self.completed = True

    def mark_incomplete(self):
        self.completed = False

    def __str__(self):
        status = "✔" if self.completed else "✘"
        return f"[{status}] ({self.task_id}) {self.description}"


class ToDoApp:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    # -------------------------
    # Add Task
    # -------------------------
    def add_task(self, description):
        description = description.strip()

        if not description:
            print("\nTask description cannot be empty.")
            return

        for task in self.tasks.values():
            if task.description.lower() == description.lower():
                print("\nTask already exists.")
                return

        task = Task(self.next_id, description)
        self.tasks[self.next_id] = task

        print(f"\nTask added successfully! (ID: {self.next_id})")
        self.next_id += 1

    # -------------------------
    # View All Tasks
    # -------------------------
    def view_all_tasks(self):
        if not self.tasks:
            print("\nNo tasks available.")
            return

        print("\n========== ALL TASKS ==========")

        for task in sorted(self.tasks.values(), key=lambda t: t.task_id):
            print(task)

        total = len(self.tasks)
        completed = sum(task.completed for task in self.tasks.values())

        print("-" * 30)
        print(f"Total     : {total}")
        print(f"Completed : {completed}")
        print(f"Pending   : {total - completed}")

    # -------------------------
    # View Pending
    # -------------------------
    def view_pending_tasks(self):
        pending = [task for task in self.tasks.values() if not task.completed]

        if not pending:
            print("\nNo pending tasks.")
            return

        print("\n====== PENDING TASKS ======")

        for task in sorted(pending, key=lambda t: t.task_id):
            print(task)

    # -------------------------
    # View Completed
    # -------------------------
    def view_completed_tasks(self):
        completed = [task for task in self.tasks.values() if task.completed]

        if not completed:
            print("\nNo completed tasks.")
            return

        print("\n===== COMPLETED TASKS =====")

        for task in sorted(completed, key=lambda t: t.task_id):
            print(task)

    # -------------------------
    # Mark Complete
    # -------------------------
    def mark_task_complete(self):
        self.view_pending_tasks()

        if not any(not t.completed for t in self.tasks.values()):
            return

        try:
            task_id = int(input("\nEnter Task ID: "))

            if task_id not in self.tasks:
                print("Task ID not found.")
                return

            if self.tasks[task_id].completed:
                print("Task already completed.")
            else:
                self.tasks[task_id].mark_complete()
                print("Task marked as completed.")

        except ValueError:
            print("Please enter a valid number.")

    # -------------------------
    # Mark Incomplete
    # -------------------------
    def mark_task_incomplete(self):
        self.view_completed_tasks()

        if not any(t.completed for t in self.tasks.values()):
            return

        try:
            task_id = int(input("\nEnter Task ID: "))

            if task_id not in self.tasks:
                print("Task ID not found.")
                return

            if not self.tasks[task_id].completed:
                print("Task is already pending.")
            else:
                self.tasks[task_id].mark_incomplete()
                print("Task marked as pending.")

        except ValueError:
            print("Please enter a valid number.")

    # -------------------------
    # Edit Task
    # -------------------------
    def edit_task(self):
        self.view_all_tasks()

        if not self.tasks:
            return

        try:
            task_id = int(input("\nEnter Task ID to edit: "))

            if task_id not in self.tasks:
                print("Task ID not found.")
                return

            new_desc = input("Enter new description: ").strip()

            if not new_desc:
                print("Description cannot be empty.")
                return

            self.tasks[task_id].description = new_desc

            print("Task updated successfully.")

        except ValueError:
            print("Please enter a valid number.")

    # -------------------------
    # Delete Task
    # -------------------------
    def delete_task(self):
        self.view_all_tasks()

        if not self.tasks:
            return

        try:
            task_id = int(input("\nEnter Task ID to delete: "))

            if task_id not in self.tasks:
                print("Task ID not found.")
                return

            confirm = input("Are you sure? (y/n): ").lower()

            if confirm == "y":
                deleted = self.tasks.pop(task_id)
                print(f"Task '{deleted.description}' deleted.")
            else:
                print("Deletion cancelled.")

        except ValueError:
            print("Please enter a valid number.")

    # -------------------------
    # Menu
    # -------------------------
    def show_menu(self):
        print("\n" + "=" * 40)
        print("        TO-DO LIST APPLICATION")
        print("=" * 40)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. View Pending Tasks")
        print("4. View Completed Tasks")
        print("5. Mark Task as Complete")
        print("6. Mark Task as Incomplete")
        print("7. Edit Task")
        print("8. Delete Task")
        print("9. Exit")
        print("=" * 40)


def main():
    app = ToDoApp()

    # Sample Tasks
    app.add_task("Read Python documentation")
    app.add_task("Practice data structures")
    app.add_task("Build portfolio project")

    while True:
        app.show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            description = input("Enter task description: ")
            app.add_task(description)

        elif choice == "2":
            app.view_all_tasks()

        elif choice == "3":
            app.view_pending_tasks()

        elif choice == "4":
            app.view_completed_tasks()

        elif choice == "5":
            app.mark_task_complete()

        elif choice == "6":
            app.mark_task_incomplete()

        elif choice == "7":
            app.edit_task()

        elif choice == "8":
            app.delete_task()

        elif choice == "9":
            print("\nThank you for using the To-Do List App!")
            break

        else:
            print("Invalid choice. Please select between 1 and 9.")


if __name__ == "__main__":
    main()