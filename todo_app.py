import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os
from datetime import datetime

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List Application")
        self.root.geometry("600x500")
        self.root.configure(bg="#f0f0f0")
        
        self.tasks = []
        self.data_file = "tasks.json"
        
        self.load_tasks()
        
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title_label = tk.Label(
            self.root,
            text="My To-Do List",
            font=("Arial", 24, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        title_label.pack(pady=15)
        
        # Frame for task input
        input_frame = tk.Frame(self.root, bg="#f0f0f0")
        input_frame.pack(pady=10, padx=20, fill=tk.X)
        
        self.task_entry = tk.Entry(
            input_frame,
            font=("Arial", 12),
            width=40
        )
        self.task_entry.pack(side=tk.LEFT, padx=5)
        self.task_entry.bind("<Return>", lambda event: self.add_task())
        
        add_button = tk.Button(
            input_frame,
            text="Add Task",
            command=self.add_task,
            font=("Arial", 10, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=15,
            pady=5,
            relief=tk.RAISED
        )
        add_button.pack(side=tk.LEFT, padx=5)
        
        # Frame for task list
        list_frame = tk.Frame(self.root, bg="#f0f0f0")
        list_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Task listbox
        self.task_listbox = tk.Listbox(
            list_frame,
            font=("Arial", 11),
            yscrollcommand=scrollbar.set,
            selectmode=tk.SINGLE,
            height=15,
            bg="white",
            fg="#333333"
        )
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)
        
        # Frame for action buttons
        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(pady=15)
        
        # Edit button
        edit_button = tk.Button(
            button_frame,
            text="Edit Task",
            command=self.edit_task,
            font=("Arial", 10),
            bg="#2196F3",
            fg="white",
            padx=12,
            pady=5,
            relief=tk.RAISED
        )
        edit_button.pack(side=tk.LEFT, padx=5)
        
        # Delete button
        delete_button = tk.Button(
            button_frame,
            text="Delete Task",
            command=self.delete_task,
            font=("Arial", 10),
            bg="#f44336",
            fg="white",
            padx=12,
            pady=5,
            relief=tk.RAISED
        )
        delete_button.pack(side=tk.LEFT, padx=5)
        
        # Mark complete button
        complete_button = tk.Button(
            button_frame,
            text="Mark Complete",
            command=self.mark_complete,
            font=("Arial", 10),
            bg="#FF9800",
            fg="white",
            padx=12,
            pady=5,
            relief=tk.RAISED
        )
        complete_button.pack(side=tk.LEFT, padx=5)
        
        # Clear completed button
        clear_button = tk.Button(
            button_frame,
            text="Clear Completed",
            command=self.clear_completed,
            font=("Arial", 10),
            bg="#9E9E9E",
            fg="white",
            padx=12,
            pady=5,
            relief=tk.RAISED
        )
        clear_button.pack(side=tk.LEFT, padx=5)
        
        # Status bar
        self.status_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 9),
            bg="#f0f0f0",
            fg="#666666"
        )
        self.status_label.pack(pady=5)
        
        self.refresh_task_list()
        
    def add_task(self):
        task_text = self.task_entry.get().strip()
        
        if not task_text:
            messagebox.showwarning("Warning", "Please enter a task!")
            return
        
        task = {
            "text": task_text,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.tasks.append(task)
        self.save_tasks()
        self.task_entry.delete(0, tk.END)
        self.refresh_task_list()
        self.update_status()
        
    def edit_task(self):
        selected_index = self.task_listbox.curselection()
        
        if not selected_index:
            messagebox.showwarning("Warning", "Please select a task to edit!")
            return
        
        index = selected_index[0]
        current_task = self.tasks[index]
        
        new_text = simpledialog.askstring(
            "Edit Task",
            "Edit the task:",
            initialvalue=current_task["text"]
        )
        
        if new_text and new_text.strip():
            self.tasks[index]["text"] = new_text.strip()
            self.save_tasks()
            self.refresh_task_list()
            
    def delete_task(self):
        selected_index = self.task_listbox.curselection()
        
        if not selected_index:
            messagebox.showwarning("Warning", "Please select a task to delete!")
            return
        
        index = selected_index[0]
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this task?"):
            del self.tasks[index]
            self.save_tasks()
            self.refresh_task_list()
            self.update_status()
            
    def mark_complete(self):
        selected_index = self.task_listbox.curselection()
        
        if not selected_index:
            messagebox.showwarning("Warning", "Please select a task to mark as complete!")
            return
        
        index = selected_index[0]
        self.tasks[index]["completed"] = not self.tasks[index]["completed"]
        self.save_tasks()
        self.refresh_task_list()
        self.update_status()
        
    def clear_completed(self):
        completed_count = sum(1 for task in self.tasks if task["completed"])
        
        if completed_count == 0:
            messagebox.showinfo("Info", "No completed tasks to clear!")
            return
        
        if messagebox.askyesno(
            "Confirm",
            f"Are you sure you want to delete {completed_count} completed task(s)?"
        ):
            self.tasks = [task for task in self.tasks if not task["completed"]]
            self.save_tasks()
            self.refresh_task_list()
            self.update_status()
            
    def refresh_task_list(self):
        self.task_listbox.delete(0, tk.END)
        
        for task in self.tasks:
            display_text = task["text"]
            if task["completed"]:
                display_text = "✓ " + display_text
            
            self.task_listbox.insert(tk.END, display_text)
            
            # Color code completed tasks
            if task["completed"]:
                self.task_listbox.itemconfig(
                    self.task_listbox.size() - 1,
                    {"fg": "green"}
                )
                
    def update_status(self):
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task["completed"])
        pending = total - completed
        
        status_text = f"Total: {total} | Completed: {completed} | Pending: {pending}"
        self.status_label.config(text=status_text)
        
    def save_tasks(self):
        try:
            with open(self.data_file, "w") as f:
                json.dump(self.tasks, f, indent=2)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save tasks: {str(e)}")
            
    def load_tasks(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r") as f:
                    self.tasks = json.load(f)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load tasks: {str(e)}")
                self.tasks = []
        else:
            self.tasks = []

def main():
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
