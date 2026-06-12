# To-Do List Application

A Python-based GUI To-Do List application built with tkinter that helps users manage and organize their tasks efficiently.

## Features

- **Add Tasks**: Create new tasks with a simple text input
- **Edit Tasks**: Modify existing tasks
- **Delete Tasks**: Remove tasks you no longer need
- **Mark Complete**: Toggle task completion status
- **Clear Completed**: Remove all completed tasks at once
- **Data Persistence**: Tasks are automatically saved to a JSON file
- **Task Statistics**: View total, completed, and pending task counts

## Requirements

- Python 3.x
- tkinter (usually included with Python)

## Installation

1. Ensure you have Python installed on your system
2. No additional packages required - tkinter is built into Python

## Usage

1. Run the application:
   ```bash
   python todo_app.py
   ```

2. **Add a Task**:
   - Type your task in the text field
   - Press Enter or click "Add Task"

3. **Edit a Task**:
   - Select a task from the list
   - Click "Edit Task"
   - Modify the task text in the dialog

4. **Delete a Task**:
   - Select a task from the list
   - Click "Delete Task"
   - Confirm the deletion

5. **Mark Task as Complete**:
   - Select a task from the list
   - Click "Mark Complete"
   - Completed tasks show with a ✓ and green text

6. **Clear Completed Tasks**:
   - Click "Clear Completed"
   - Confirm to remove all completed tasks

## Data Storage

Tasks are automatically saved to `tasks.json` in the same directory as the application. The file is created when you add your first task and is updated whenever you make changes.

## Application Interface

- **Title Bar**: Shows "My To-Do List"
- **Input Field**: Enter new tasks here
- **Task List**: Displays all tasks with completion status
- **Action Buttons**: Edit, Delete, Mark Complete, Clear Completed
- **Status Bar**: Shows task statistics (Total, Completed, Pending)

## Keyboard Shortcuts

- **Enter**: Add task (when input field is focused)

## Notes

- Tasks are saved automatically after each operation
- The application remembers your tasks between sessions
- Completed tasks are visually marked with a checkmark and green color
