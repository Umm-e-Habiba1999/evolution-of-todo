"""Database repository for Todo entities using SQLModel."""

from typing import List, Optional
from datetime import datetime
from sqlmodel import Session, select

from ..models.todo import Todo
from ..utils.errors import TodoNotFoundError


class TaskRepository:
    """Database repository for Todo CRUD operations with user isolation."""

    def __init__(self, session: Session) -> None:
        """Initialize repository with database session.

        Args:
            session: SQLModel session
        """
        self._session = session

    def add(
        self,
        user_id: int,
        title: str,
        description: str,
        status: str = "incomplete"
    ) -> Todo:
        """Add a new todo for a specific user."""
        todo = Todo(
            user_id=user_id,
            title=title,
            description=description,
            status=status,
            completed=(status == "complete")  # Sync completed field with status
        )
        self._session.add(todo)
        self._session.commit()
        self._session.refresh(todo)
        return todo

    def get_all(self, user_id: int) -> List[Todo]:
        """Retrieve all todos for a specific user."""
        statement = select(Todo).where(Todo.user_id == user_id).order_by(Todo.id)
        return list(self._session.exec(statement).all())

    def get_by_id(self, user_id: int, task_id: int) -> Optional[Todo]:
        """Retrieve a specific todo by ID, ensuring user ownership."""
        statement = select(Todo).where(Todo.id == task_id, Todo.user_id == user_id)
        return self._session.exec(statement).first()

    def update(
        self,
        user_id: int,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        status: Optional[str] = None,
    ) -> Todo:
        """Update a todo with new values (must belong to user)."""
        todo = self.get_by_id(user_id, task_id)
        if todo is None:
            raise TodoNotFoundError(f"Task with ID {task_id} not found")

        if title is not None:
            todo.title = title
        if description is not None:
            todo.description = description
        if status is not None:
            todo.status = status
            # Sync completed field with status
            todo.completed = (status == "complete")

        todo.updated_at = datetime.utcnow()
        self._session.add(todo)
        self._session.commit()
        self._session.refresh(todo)
        return todo

    def delete(self, user_id: int, task_id: int) -> bool:
        """Delete a todo by ID (must belong to user)."""
        todo = self.get_by_id(user_id, task_id)
        if todo is None:
            return False
        self._session.delete(todo)
        self._session.commit()
        return True

    def mark_complete(self, user_id: int, task_id: int) -> Todo:
        """Mark a todo as complete."""
        return self.update(user_id, task_id, status="complete")

    def mark_incomplete(self, user_id: int, task_id: int) -> Todo:
        """Mark a todo as incomplete."""
        return self.update(user_id, task_id, status="incomplete")

    def get_user_task_count(self, user_id: int) -> int:
        """Get count of tasks for a specific user."""
        statement = select(Todo).where(Todo.user_id == user_id)
        return len(list(self._session.exec(statement).all()))
