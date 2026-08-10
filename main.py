

class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.status = "Pending"

    def complete(self):
        self.status = "Completed"

    def display(self, number):
        print(f"{number}. {self.title} - {self.status}")
        print(f"   Description: {self.description}")


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        print("Task added successfully!")

    def view_tasks(self):
        if len(self.tasks) == 0:
            print("No tasks available.")
            return

        print("\n=== TASKS ===")
        for number, task in enumerate(self.tasks, start=1):
            task.display(number)

    def complete_task(self, task_number):
        if task_number < 1 or task_number > len(self.tasks):
            print("Invalid task number.")
            return

        self.tasks[task_number - 1].complete()
        print("Task completed successfully!")

    def remove_task(self, task_number):
        if task_number < 1 or task_number > len(self.tasks):
            print("Invalid task number.")
            return

        removed_task = self.tasks.pop(task_number - 1)
        print(f"Task '{removed_task.title}' removed successfully!")


def main():
    manager = TaskManager()

    while True:
        print("\n=== TASK TRACKING SYSTEM ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Remove Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")

            task = Task(title, description)
            manager.add_task(task)

        elif choice == "2":
            manager.view_tasks()

        elif choice == "3":
            try:
                task_number = int(input("Enter task number: "))
                manager.complete_task(task_number)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            try:
                task_number = int(input("Enter task number: "))
                manager.remove_task(task_number)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

