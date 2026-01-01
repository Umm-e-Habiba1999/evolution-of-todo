"""Pydantic schemas for Phase II Todo API."""

from typing import Literal, Optional
from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    """Schema for creating a new todo.

    Used for POST /api/todos endpoint.
    """
    title: str = Field(
        min_length=1,
        max_length=100,
        description="The title of the todo (1-100 characters)"
    )
    description: str = Field(
        min_length=1,
        max_length=280,
        description="The description of the todo (1-280 characters)"
    )


class TodoUpdate(BaseModel):
    """Schema for partially updating a todo.

    Used for PATCH /api/todos/{todo_id} endpoint.
    All fields are optional.
    """
    title: Optional[str] = Field(
        None,
        min_length=1,
        max_length=100,
        description="The new title of the todo (1-100 characters)"
    )
    description: Optional[str] = Field(
        None,
        min_length=1,
        max_length=280,
        description="The new description of the todo (1-280 characters)"
    )
    status: Optional[Literal["complete", "incomplete"]] = Field(
        None,
        description="The new status of the todo"
    )


class TodoReplace(BaseModel):
    """Schema for replacing an entire todo.

    Used for PUT /api/todos/{todo_id} endpoint.
    All fields are required.
    """
    title: str = Field(
        min_length=1,
        max_length=100,
        description="The new title of the todo (1-100 characters)"
    )
    description: str = Field(
        min_length=1,
        max_length=280,
        description="The new description of the todo (1-280 characters)"
    )
    status: Literal["complete", "incomplete"] = Field(
        description="The status of the todo"
    )


class TodoResponse(BaseModel):
    """Schema for todo responses.

    Used for all API responses returning todo data.
    """
    id: int = Field(description="The unique identifier of the todo")
    title: str = Field(description="The title of the todo")
    description: str = Field(description="The description of the todo")
    status: Literal["complete", "incomplete"] = Field(
        description="The completion status of the todo"
    )

    model_config = {"from_attributes": True}
