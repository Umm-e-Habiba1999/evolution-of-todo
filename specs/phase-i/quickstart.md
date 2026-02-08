# Quickstart: Phase I Todo List

## Running the Application

```bash
python todo.py
```

## First Run

When you run the application, you will see:

```
=== TODO LIST ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit

Enter your choice (1-7):
```

## Usage Examples

### Adding a Task

```
Enter your choice (1-7): 1
Enter task description: Buy groceries
Task added successfully! (ID: 1)
```

### Viewing Tasks

```
Enter your choice (1-7): 2
=== TASKS ===
[1] [ ] Buy groceries

1 tasks total
```

### Marking a Task Complete

```
Enter your choice (1-7): 5
Enter task ID to mark complete: 1
Task marked as complete!
```

View tasks again to confirm:

```
[1] [X] Buy groceries
```

### Updating a Task

```
Enter your choice (1-7): 3
Enter task ID to update: 1
Enter new description: Buy groceries and prepare dinner
Task updated successfully!
```

### Deleting a Task

```
Enter your choice (1-7): 4
Enter task ID to delete: 1
Task deleted successfully!
```

### Exiting

```
Enter your choice (1-7): 7
Goodbye!
```

## Error Handling

### Invalid Menu Selection

```
Enter your choice (1-7): 9
Error: Please enter a number between 1 and 7.
```

### Empty Description

```
Enter your choice (1-7): 1
Enter task description:
Error: Description cannot be empty.
```

### Non-Existent Task ID

```
Enter your choice (1-7): 4
Enter task ID to delete: 999
Error: No task found with ID 999.
```

## Requirements

- Python 3.10 or higher
- No external dependencies required
