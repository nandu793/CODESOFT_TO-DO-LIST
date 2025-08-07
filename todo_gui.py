import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

TASKS_FILE = "tasks.json"


class Task:
    def __init__(self, title, description="", completed=False):
        self.title = title
        self.description = description
        self.completed = completed

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    @staticmethod
    def from_dict(data):
        return Task(data["title"], data["description"], data["completed"])


class TaskManager:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def add_task(self, title, description=""):
        task = Task(title, description)
        self.tasks.append(task)
        self.save_tasks()

    def mark_task_completed(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = True
            self.save_tasks()

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            self.save_tasks()

    def save_tasks(self):
        with open(TASKS_FILE, "w") as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=4)

    def load_tasks(self):
        if os.path.exists(TASKS_FILE):
            with open(TASKS_FILE, "r") as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(item) for item in data]


class ToDoApp:
    def __init__(self, root):
        self.manager = TaskManager()
        self.root = root
        self.root.title("To-Do List App")

        self.frame = tk.Frame(root)
        self.frame.pack(padx=10, pady=10)

        self.listbox = tk.Listbox(self.frame, width=50, selectmode=tk.SINGLE)
        self.listbox.pack()

        self.refresh_tasks()

        self.add_button = tk.Button(self.frame, text="Add Task", command=self.add_task)
        self.add_button.pack(pady=5)

        self.complete_button = tk.Button(self.frame, text="Mark as Completed", command=self.complete_task)
        self.complete_button.pack(pady=5)

        self.delete_button = tk.Button(self.frame, text="Delete Task", command=self.delete_task)
        self.delete_button.pack(pady=5)

    def refresh_tasks(self):
        self.listbox.delete(0, tk.END)
        for idx, task in enumerate(self.manager.tasks):
            status = "✓" if task.completed else "✗"
            self.listbox.insert(tk.END, f"{idx + 1}. [{status}] {task.title} - {task.description}")

    def add_task(self):
        title = simpledialog.askstring("Task Title", "Enter task title:")
        if title:
            description = simpledialog.askstring("Task Description", "Enter task description (optional):")
            self.manager.add_task(title, description or "")
            self.refresh_tasks()

    def complete_task(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a task to mark as completed.")
            return
        index = selection[0]
        self.manager.mark_task_completed(index)
        self.refresh_tasks()

    def delete_task(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a task to delete.")
            return
        index = selection[0]
        self.manager.delete_task(index)
        self.refresh_tasks()


if __name__ == "__main__":
    root = tk.Tk()
    root.title("My To-Do List")
    app = ToDoApp(root)
    root.mainloop()


