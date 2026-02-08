"""Task data model for the Todo List application."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique integer identifier within the session.
        description: Task content (1-280 characters, non-empty).
        completed: Boolean indicating if task is complete.
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate task data after initialization."""
        if not self.description:
            raise ValueError("Description cannot be empty.")
        if len(self.description) > 280:
            raise ValueError("Description cannot exceed 280 characters.")
        if not isinstance(self.completed, bool):
            raise ValueError("Completed must be a boolean.")
