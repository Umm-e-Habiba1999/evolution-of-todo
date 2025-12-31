# Data Model: Phase I - In-Memory Todo List

This document defines the entity structures, validation rules, and relationships for Phase I.

## Entities

### Task

Represents a single todo item stored in-memory during the application session.

**Fields**:

| Field | Type | Constraints | Default | Description |
|-------|------|-------------|---------|-------------|
| `id` | int | unique, positive, sequential | auto-assigned | Unique identifier within session |
| `description` | str | 1-280 characters, required | N/A | Task content |
| `completed` | bool | required | false | Completion status |

**Python Representation**:

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        if not self.description:
            raise ValueError("Description cannot be empty")
        if len(self.description) > 280:
            raise ValueError("Description cannot exceed 280 characters")
        if not isinstance(self.completed, bool):
            raise ValueError("Completed must be a boolean")
```

**State Transitions**:

```
         ┌──────────────┐
         │  Created     │
         │ (completed   │
         │  = False)    │
         └──────┬───────┘
                │
         Mark Complete
                │
                ▼
         ┌──────────────┐
         │   Complete   │
         │ (completed   │
         │  = True)     │
         └──────┬───────┘
                │
         Mark Incomplete
                │
                ▼
         ┌──────────────┐
         │  Created     │
         │ (completed   │
         │  = False)    │
         └──────────────┘
```

Note: Tasks can only transition between two states (complete/incomplete). No other state transitions exist in Phase I.

## Repository

### TaskRepository

Manages in-memory storage of Task entities.

**Responsibilities**:
- Store tasks in a Python list
- Generate unique sequential IDs
- Provide CRUD operations
- Validate task existence

**Python Representation**:

```python
from typing import List, Optional
from task import Task

class TaskRepository:
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, description: str) -> Task:
        """Create and store a new task."""
        task = Task(id=self._next_id, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all(self) -> List[Task]:
        """Return all tasks in insertion order."""
        return self._tasks.copy()

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Find task by ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update(self, task_id: int, description: str) -> Task:
        """Update task description."""
        task = self.get_by_id(task_id)
        if task is None:
            raise ValueError(f"No task found with ID {task_id}")
        task.description = description
        return task

    def delete(self, task_id: int) -> bool:
        """Delete task by ID. Returns True if deleted."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def mark_complete(self, task_id: int) -> Task:
        """Mark task as complete."""
        task = self.get_by_id(task_id)
        if task is None:
            raise ValueError(f"No task found with ID {task_id}")
        task.completed = True
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark task as incomplete."""
        task = self.get_by_id(task_id)
        if task is None:
            raise ValueError(f"No task found with ID {task_id}")
        task.completed = False
        return task

    def count(self) -> int:
        """Return total number of tasks."""
        return len(self._tasks)
```

## Validation Rules

### Description Validation

| Rule | Constraint | Error Message |
|------|------------|---------------|
| Not empty | `len(description) >= 1` | "Description cannot be empty." |
| Max length | `len(description) <= 280` | (implicit - users unlikely to exceed) |
| Required | Always required | N/A |

### ID Validation

| Rule | Constraint | Error Message |
|------|------------|---------------|
| Numeric | User input parses as int | "Error: Please enter a valid number." |
| Exists | ID maps to existing task | "Error: No task found with ID {id}." |

## Output Format

### Task Display Format

```
[ID] [STATUS] Description
```

Where `STATUS` is:
- `[ ]` for incomplete tasks
- `[X]` for complete tasks

**Example Output**:

```
=== TASKS ===
[1] [ ] Buy groceries
[2] [ ] Call dentist
[3] [X] Finish report

3 tasks total
```

### Truncation

Descriptions exceeding 50 characters are truncated in display:

```
[1] [ ] This is a very long task description that exceed...
```

## Constraints Summary

- **Storage**: In-memory Python list
- **Session Scope**: Data exists only during application run
- **Max Tasks**: Only constrained by memory (theoretical limit ~2GB of tasks)
- **No Persistence**: Data lost on application exit
