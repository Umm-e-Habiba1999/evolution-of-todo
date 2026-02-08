"""Pydantic schemas for Phase II Todo API."""

from typing import Literal, Optional
from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    """Schema for creating a new task.

    Used for POST /api/tasks endpoint.
    """
    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="The title of the task (1-100 characters)"
    )
    description: str = Field(
        ...,
        min_length=1,
        max_length=280,
        description="The description of the task (1-280 characters)"
    )


class TaskUpdate(BaseModel):
    """Schema for partially updating a task.

    Used for PATCH /api/tasks/{task_id} endpoint.
    All fields are optional.
    """
    title: Optional[str] = Field(
        None,
        min_length=1,
        max_length=100,
        description="The new title of the task (1-100 characters)"
    )
    description: Optional[str] = Field(
        None,
        min_length=1,
        max_length=280,
        description="The new description of the task (1-280 characters)"
    )
    status: Optional[Literal["complete", "incomplete"]] = Field(
        None,
        description="The new status of the task"
    )


class TaskReplace(BaseModel):
    """Schema for replacing an entire task.

    Used for PUT /api/tasks/{task_id} endpoint.
    All fields are required.
    """
    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="The new title of the task (1-100 characters)"
    )
    description: str = Field(
        ...,
        min_length=1,
        max_length=280,
        description="The new description of the task (1-280 characters)"
    )
    status: Literal["complete", "incomplete"] = Field(
        ...,
        description="The status of the task"
    )


class TaskResponse(BaseModel):
    """Schema for task responses.

    Used for all API responses returning task data.
    """
    id: int = Field(..., description="The unique identifier of the task")
    user_id: int = Field(..., description="The owner user ID of the task")
    title: str = Field(..., description="The title of the task")
    description: str = Field(..., description="The description of the task")
    status: Literal["complete", "incomplete"] = Field(
        ...,
        description="The completion status of the task"
    )
    priority: str = Field(default="Medium", description="Priority level of the task")
    intelligence: Optional[dict] = Field(
        None,
        description="AI intelligence enhancement information"
    )

    model_config = {"from_attributes": True}


# Backward compatibility aliases
TodoCreate = TaskCreate
TodoUpdate = TaskUpdate
TodoReplace = TaskReplace
TodoResponse = TaskResponse
