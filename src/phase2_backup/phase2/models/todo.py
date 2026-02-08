"""Todo models for Phase II Todo API with Task compatibility."""

from pydantic import BaseModel
from typing import Optional, Literal
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime


class Todo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=280)
    completed: bool = Field(default=False)
    user_id: int = Field(foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    # New status field to match Task schema
    status: str = Field(default="incomplete")

    # Relationship to User
    owner: Optional["User"] = Relationship(back_populates="todos")


# Handle forward reference
from .user import User
Todo.model_rebuild()


class TodoCreate(BaseModel):
    title: str
    description: str
    completed: bool = False

    class Config:
        from_attributes = True


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

    class Config:
        from_attributes = True


class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool
    user_id: int
    created_at: datetime
    updated_at: datetime
    status: str = "incomplete"

    class Config:
        from_attributes = True


# Task compatibility aliases
TaskCreate = TodoCreate
TaskUpdate = TodoUpdate
TaskReplace = TodoUpdate  # For backward compatibility
TaskResponse = TodoResponse
