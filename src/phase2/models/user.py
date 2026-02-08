"""User model for Phase II using SQLModel."""

from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship


class User(SQLModel, table=True):
    """Represents an authenticated user in the database."""

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True, min_length=3, max_length=50)
    email: str = Field(index=True, unique=True)
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to Todos - using string reference to avoid circular import
    todos: List["Todo"] = Relationship(back_populates="owner")


# Forward reference setup - this will be called after Todo is defined
def model_rebuild():
    from .todo import Todo
    User.update_forward_refs()