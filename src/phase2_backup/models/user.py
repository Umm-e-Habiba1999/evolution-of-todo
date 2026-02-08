"""User model for Phase II Todo API."""

from pydantic import BaseModel
from typing import List, Optional
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, max_length=50)
    email: str = Field(unique=True, max_length=100)
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to Todos
    todos: List["Todo"] = Relationship(back_populates="owner")


# Handle forward reference
from .todo import Todo
User.model_rebuild()


class UserCreate(BaseModel):
    username: str
    email: str
    password: str

    class Config:
        from_attributes = True


class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True
