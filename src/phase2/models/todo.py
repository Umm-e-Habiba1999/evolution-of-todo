"""Todo model for Phase II using SQLModel."""

from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship


class Todo(SQLModel, table=True):
    """Represents a todo item belonging to a user in the database."""

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=280)
    status: str = Field(default="incomplete")  # "complete" or "incomplete"
    priority: str = Field(default="Medium")  # "Low", "Medium", "High"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to User - using string reference to avoid circular import
    owner: Optional["User"] = Relationship(back_populates="todos")


# Forward reference setup - this will be called after User is defined
def model_rebuild():
    from .user import User
    Todo.update_forward_refs()
