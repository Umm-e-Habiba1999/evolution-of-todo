"""In-memory repository for Phase II Todo application."""

from typing import List, Optional

from ..models.todo import Todo
from ..utils.errors import TodoNotFoundError


class TaskRepository:
    """In-memory repository for Todo CRUD operations."""

    def __init__(self) -> None:
        """Initialize repository with empty task list."""
        self._tasks: List[Todo] = []

    def get_next_id(self) -> int:
        """Generate next sequential ID.

        Returns:
            The next ID to assign (1 if empty, otherwise max + 1)
        """
        if not self._tasks:
            return 1
        return max(task.id for task in self._tasks) + 1

    def add(self, title: str, description: str, status: str = "incomplete") -> Todo:
        """Add a new todo to the repository.

        Args:
            title: The todo title
            description: The todo description
            status: The todo status (defaults to "incomplete")

        Returns:
            The created Todo instance with assigned ID
        """
        todo_id = self.get_next_id()
        todo = Todo(id=todo_id, title=title, description=description, status=status)
        self._tasks.append(todo)
        return todo

    def get_all(self) -> List[Todo]:
        """Retrieve all todos.

        Returns:
            List of all todos in repository
        """
        return self._tasks.copy()

    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """Retrieve a specific todo by ID.

        Args:
            todo_id: The ID of todo to retrieve

        Returns:
            The Todo if found, None otherwise
        """
        for task in self._tasks:
            if task.id == todo_id:
                return task
        return None

    def update(
        self,
        todo_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        status: Optional[str] = None,
    ) -> Todo:
        """Update a todo with new values.

        Args:
            todo_id: The ID of todo to update
            title: New title (optional)
            description: New description (optional)
            status: New status (optional)

        Returns:
            The updated Todo

        Raises:
            TodoNotFoundError: If todo_id does not exist
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            raise TodoNotFoundError(f"Todo with ID {todo_id} not found")
        if title is not None:
            todo.title = title
        if description is not None:
            todo.description = description
        if status is not None:
            todo.status = status
        return todo

    def delete(self, todo_id: int) -> bool:
        """Delete a todo by ID.

        Args:
            todo_id: The ID of todo to delete

        Returns:
            True if deleted, False if not found
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            return False
        self._tasks.remove(todo)
        return True

    def mark_complete(self, todo_id: int) -> Todo:
        """Mark a todo as complete.

        Args:
            todo_id: The ID of todo to mark

        Returns:
            The updated Todo

        Raises:
            TodoNotFoundError: If todo_id does not exist
        """
        return self.update(todo_id, status="complete")

    def mark_incomplete(self, todo_id: int) -> Todo:
        """Mark a todo as incomplete.

        Args:
            todo_id: The ID of todo to mark

        Returns:
            The updated Todo

        Raises:
            TodoNotFoundError: If todo_id does not exist
        """
        return self.update(todo_id, status="incomplete")
