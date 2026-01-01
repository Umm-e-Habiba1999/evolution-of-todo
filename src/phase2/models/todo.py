"""Todo domain model for Phase II."""

from typing import Literal


class Todo:
    """Represents a single todo item."""

    def __init__(
        self,
        id: int,
        title: str,
        description: str,
        status: Literal["complete", "incomplete"] = "incomplete",
    ):
        self.id = id
        self.title = title
        self.description = description
        self.status = status

    def __eq__(self, other: object) -> bool:
        """Check equality based on id."""
        if not isinstance(other, Todo):
            return False
        return self.id == other.id

    def __repr__(self) -> str:
        return f"Todo(id={self.id}, title='{self.title}', status='{self.status}')"
