"""
Task 1: TO-DO LIST Application
A command-line application for managing and organizing tasks efficiently.
"""

import json
import os
from datetime import datetime


class TodoList:
    def __init__(self, filename="todo_list.json"):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        """Load tasks from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []

    def save_tasks(self):
        """Save tasks to JSON file."""
        with open(self.filename, "w") as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, description):
        """Add a new task to the list."""
        task = {
            "id": len(self.tasks) + 1,
            "description": description,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"✓ Task added: {description}")

    def view_tasks(self):
        """Display all tasks."""
        if not self.tasks:
            print("\nNo tasks in your to-do list!")
            return

        print("\n" + "=" * 60)
        print("YOUR TO-DO LIST")
        print("=" * 60)
        for task in self.tasks:
            status = "✓" if task["completed"] else "○"
            print(f"{task['id']}. [{status}] {task['description']}")
            print(f"   Created: {task['created_at']}")
        print("=" * 60)

    def update_task(self, task_id, new_description):
        """Update a task's description."""
        for task in self.tasks:
            if task["id"] == task_id:
                task["description"] = new_description
                task["created_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.save_tasks()
                print(f"✓ Task {task_id} updated successfully!")
                return
        print(f"✗ Task {task_id} not found!")

    def mark_complete(self, task_id):
        """Mark a task as completed."""
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                self.save_tasks()
                print(f"✓ Task {task_id} marked as completed!")
                return
        print(f"✗ Task {task_id} not found!")

    def mark_incomplete(self, task_id):
        """Mark a task as incomplete."""
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = False
                self.save_tasks()
                print(f"✓ Task {task_id} marked as incomplete!")
                return
        print(f"✗ Task {task_id} not found!")

    def delete_task(self, task_id):
        """Delete a task from the list."""
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                deleted = self.tasks.pop(i)
                # Reassign IDs
                for j, t in enumerate(self.tasks):
                    t["id"] = j + 1
                self.save_tasks()
                print(f"✓ Task '{deleted['description']}' deleted successfully!")
                return
        print(f"✗ Task {task_id} not found!")

    def clear_completed(self):
        """Remove all completed tasks."""
        initial_count = len(self.tasks)
        self.tasks = [task for task in self.tasks if not task["completed"]]
        # Reassign IDs
        for i, task in enumerate(self.tasks):
            task["id"] = i + 1
        self.save_tasks()
        removed = initial_count - len(self.tasks)
        print(f"✓ Removed {removed} completed task(s)!")


def main():
    todo = TodoList()

    while True:
        print("\n" + "=" * 60)
        print("TO-DO LIST APPLICATION")
        print("=" * 60)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Task as Complete")
        print("5. Mark Task as Incomplete")
        print("6. Delete Task")
        print("7. Clear Completed Tasks")
        print("8. Exit")
        print("=" * 60)

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            description = input("Enter task description: ").strip()
            if description:
                todo.add_task(description)
            else:
                print("✗ Task description cannot be empty!")

        elif choice == "2":
            todo.view_tasks()

        elif choice == "3":
            todo.view_tasks()
            try:
                task_id = int(input("\nEnter task ID to update: ").strip())
                new_description = input("Enter new description: ").strip()
                if new_description:
                    todo.update_task(task_id, new_description)
                else:
                    print("✗ Task description cannot be empty!")
            except ValueError:
                print("✗ Invalid task ID!")

        elif choice == "4":
            todo.view_tasks()
            try:
                task_id = int(input("\nEnter task ID to mark as complete: ").strip())
                todo.mark_complete(task_id)
            except ValueError:
                print("✗ Invalid task ID!")

        elif choice == "5":
            todo.view_tasks()
            try:
                task_id = int(input("\nEnter task ID to mark as incomplete: ").strip())
                todo.mark_incomplete(task_id)
            except ValueError:
                print("✗ Invalid task ID!")

        elif choice == "6":
            todo.view_tasks()
            try:
                task_id = int(input("\nEnter task ID to delete: ").strip())
                confirm = (
                    input(f"Are you sure you want to delete task {task_id}? (yes/no): ")
                    .strip()
                    .lower()
                )
                if confirm == "yes":
                    todo.delete_task(task_id)
                else:
                    print("Deletion cancelled.")
            except ValueError:
                print("✗ Invalid task ID!")

        elif choice == "7":
            confirm = (
                input("Are you sure you want to clear all completed tasks? (yes/no): ")
                .strip()
                .lower()
            )
            if confirm == "yes":
                todo.clear_completed()
            else:
                print("Operation cancelled.")

        elif choice == "8":
            print("\nThank you for using the To-Do List Application!")
            break

        else:
            print("✗ Invalid choice! Please enter a number between 1-8.")


if __name__ == "__main__":
    main()
