"""SQLModel models for the Todo application."""

from typing import Optional
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime


class UserBase(SQLModel):
    """Base model for user data."""
    username: str = Field(unique=True, min_length=3, max_length=50)
    email: str = Field(unique=True)


class User(UserBase, table=True):
    """User model for the database."""
    id: Optional[int] = Field(default=None, primary_key=True)
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to todos
    todos: list["Todo"] = Relationship(back_populates="owner")


class TodoBase(SQLModel):
    """Base model for todo data."""
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=280)
    status: str = Field(default="incomplete")  # "incomplete" or "complete"
    user_id: int = Field(foreign_key="user.id")


class Todo(TodoBase, table=True):
    """Todo model for the database."""
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to user
    owner: Optional[User] = Relationship(back_populates="todos")


class UserCreate(UserBase):
    """Model for creating a new user."""
    password: str


class UserRead(UserBase):
    """Model for reading user data."""
    id: int
    created_at: datetime


class UserLogin(SQLModel):
    """Model for user login."""
    username_or_email: str
    password: str


class TodoCreate(TodoBase):
    """Model for creating a new todo."""
    pass


class TodoRead(TodoBase):
    """Model for reading todo data."""
    id: int
    created_at: datetime
    updated_at: datetime


class TodoUpdate(SQLModel):
    """Model for updating a todo."""
    title: Optional[str] = Field(default=None, min_length=1, max_length=100)
    description: Optional[str] = Field(default=None, min_length=1, max_length=280)
    status: Optional[str] = Field(default=None)  # "incomplete" or "complete"


class Token(SQLModel):
    """Model for JWT token response."""
    access_token: str
    token_type: str


class TokenData(SQLModel):
    """Model for token data."""
    user_id: Optional[int] = None