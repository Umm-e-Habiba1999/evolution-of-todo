"""API endpoints for Phase II Todo application."""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional

from ..models.schemas import (
    TodoCreate,
    TodoUpdate,
    TodoReplace,
    TodoResponse,
)
from ..repository.todo_repository import TaskRepository
from ..utils.errors import TodoNotFoundError


# Initialize repository and router
repository = TaskRepository()
router = APIRouter(prefix="/api/todos", tags=["todos"])


# ============================================================================
# User Story 1: Create Todo
# ============================================================================


@router.post("", status_code=status.HTTP_201_CREATED, response_model=TodoResponse)
async def create_todo(todo: TodoCreate) -> TodoResponse:
    """Create a new todo."""
    new_todo = repository.add(
        title=todo.title,
        description=todo.description,
    )
    return TodoResponse(
        id=new_todo.id,
        title=new_todo.title,
        description=new_todo.description,
        status=new_todo.status,
    )


# ============================================================================
# User Story 2: List All Todos
# ============================================================================


@router.get("", response_model=List[TodoResponse])
async def list_todos() -> List[TodoResponse]:
    """Retrieve all todos."""
    todos = repository.get_all()
    return [
        TodoResponse(
            id=todo.id,
            title=todo.title,
            description=todo.description,
            status=todo.status,
        )
        for todo in todos
    ]


# ============================================================================
# User Story 3: Update Todo (PUT and PATCH)
# ============================================================================


@router.put("/{todo_id}", response_model=TodoResponse)
async def replace_todo(todo_id: int, todo: TodoReplace) -> TodoResponse:
    """Replace an entire todo."""
    updated_todo = repository.update(
        todo_id=todo_id,
        title=todo.title,
        description=todo.description,
        status=todo.status,
    )
    return TodoResponse(
        id=updated_todo.id,
        title=updated_todo.title,
        description=updated_todo.description,
        status=updated_todo.status,
    )


@router.patch("/{todo_id}", response_model=TodoResponse)
async def update_todo(todo_id: int, todo: TodoUpdate) -> TodoResponse:
    """Partially update a todo."""
    updated_todo = repository.update(
        todo_id=todo_id,
        title=todo.title,
        description=todo.description,
        status=todo.status,
    )
    return TodoResponse(
        id=updated_todo.id,
        title=updated_todo.title,
        description=updated_todo.description,
        status=updated_todo.status,
    )


# ============================================================================
# User Story 4: Delete Todo
# ============================================================================


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(todo_id: int) -> None:
    """Delete a todo."""
    repository.delete(todo_id)
    return None


# ============================================================================
# User Story 6: Retrieve Single Todo
# ============================================================================


@router.get("/{todo_id}", response_model=TodoResponse)
async def get_todo(todo_id: int) -> TodoResponse:
    """Retrieve a specific todo by ID."""
    todo = repository.get_by_id(todo_id)
    if todo is None:
        raise TodoNotFoundError(f"Todo with ID {todo_id} not found")
    return TodoResponse(
        id=todo.id,
        title=todo.title,
        description=todo.description,
        status=todo.status,
    )
