"""In-memory task storage for the Todo List application."""

from typing import List, Optional

from .task import Task


class TaskRepository:
    """Manages in-memory storage of Task entities.

    Provides CRUD operations and sequential ID generation.
    All data is stored in memory for the duration of the session.
    """

    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, description: str) -> Task:
        """Create and store a new task with a unique ID.

        Args:
            description: The task description (1-280 chars, non-empty).

        Returns:
            The newly created Task.
        """
        task = Task(id=self._next_id, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all(self) -> List[Task]:
        """Return all tasks in insertion order.

        Returns:
            A copy of the task list to prevent external modification.
        """
        return self._tasks.copy()

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Find a task by its ID.

        Args:
            task_id: The unique integer ID to search for.

        Returns:
            The Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update(self, task_id: int, description: str) -> Task:
        """Update a task's description.

        Args:
            task_id: The unique integer ID of the task to update.
            description: The new description (1-280 chars, non-empty).

        Returns:
            The updated Task.

        Raises:
            ValueError: If task with given ID does not exist.
        """
        task = self.get_by_id(task_id)
        if task is None:
            raise ValueError(f"No task found with ID {task_id}.")
        task.description = description
        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: The unique integer ID of the task to delete.

        Returns:
            True if task was deleted, False if not found.
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: The unique integer ID of the task.

        Returns:
            The updated Task.

        Raises:
            ValueError: If task with given ID does not exist.
        """
        task = self.get_by_id(task_id)
        if task is None:
            raise ValueError(f"No task found with ID {task_id}.")
        task.completed = True
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: The unique integer ID of the task.

        Returns:
            The updated Task.

        Raises:
            ValueError: If task with given ID does not exist.
        """
        task = self.get_by_id(task_id)
        if task is None:
            raise ValueError(f"No task found with ID {task_id}.")
        task.completed = False
        return task

    def count(self) -> int:
        """Return the total number of tasks.

        Returns:
            The count of tasks in the repository.
        """
        return len(self._tasks)
