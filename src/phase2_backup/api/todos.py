"""API endpoints for Phase II Todo application with authentication."""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from ..models.todo import (
    TaskCreate,
    TaskUpdate,
    TaskReplace,
    TaskResponse,
)
from ..repository.todo_repository import TaskRepository
from ..utils.errors import TodoNotFoundError
from .auth import get_current_user_id

# Import AI agents for intelligence enhancement
from ..agents.task_agent import TaskIntelligenceAgent

from sqlmodel import Session
from ..database import get_session


# Router with API prefix
router = APIRouter(prefix="/api", tags=["tasks"])


class UserIdPathValidator:
    """Validator to ensure path user_id matches authenticated user."""

    def __init__(self, allow_self: bool = True):
        self.allow_self = allow_self

    async def __call__(
        self,
        user_id: int,
        current_user_id: int = Depends(get_current_user_id)
    ) -> int:
        if self.allow_self and user_id == current_user_id:
            return user_id
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )


# Convenience instance
validate_user_id = UserIdPathValidator()


class TaskIntelligenceEnhancer:
    """Enhancer to add AI intelligence to task operations."""

    def __init__(self):
        self.agent = TaskIntelligenceAgent()

    def enhance_task(self, title: str, description: str = "") -> dict:
        """Enhance task with AI intelligence."""
        try:
            result = self.agent.process_task(title, description)
            return result
        except Exception as e:
            # Fallback to original values if AI processing fails
            return {
                "original_title": title,
                "improved_title": title,
                "title_improved": False,
                "priority": {"priority": "Medium", "reason": "AI processing failed", "weight": "2"},
                "recommendations": "Complete this task at your convenience.",
                "metadata": {"processing_agent": "Fallback", "error": str(e)}
            }


# ============================================================================
# User Story: Create Task
# ============================================================================


@router.post(
    "/{user_id}/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(validate_user_id)]
)
async def create_task(
    user_id: int,
    task: TaskCreate,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
) -> TaskResponse:
    """Create a new task for the authenticated user with AI intelligence enhancement."""
    task_repository = TaskRepository(session)

    # Enhance task with AI intelligence
    enhancer = TaskIntelligenceEnhancer()
    intelligence_result = enhancer.enhance_task(task.title, task.description)

    # Use improved title and add priority information
    improved_title = intelligence_result["improved_title"]
    priority_info = intelligence_result.get("priority", {"priority": "Medium"})

    new_task = task_repository.add(
        user_id=user_id,
        title=improved_title,
        description=task.description,
        status="incomplete"  # Default status
    )

    # Add intelligence metadata to response
    response = TaskResponse(
        id=new_task.id,
        user_id=new_task.user_id,
        title=new_task.title,
        description=new_task.description,
        status=new_task.status,
    )

    # Add AI enhancement info to response
    response.intelligence = {
        "title_improved": intelligence_result["title_improved"],
        "original_title": intelligence_result["original_title"],
        "priority": priority_info,
        "recommendations": intelligence_result.get("recommendations", ""),
        "processing_info": intelligence_result["metadata"]
    }

    return response


# ============================================================================
# User Story: List All Tasks
# ============================================================================


@router.get(
    "/{user_id}/tasks",
    response_model=List[TaskResponse],
    dependencies=[Depends(validate_user_id)]
)
async def list_tasks(
    user_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
) -> List[TaskResponse]:
    """Retrieve all tasks for the authenticated user."""
    task_repository = TaskRepository(session)

    tasks = task_repository.get_all(user_id)
    return [
        TaskResponse(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            status=task.status,
        )
        for task in tasks
    ]


# ============================================================================
# User Story: Get Single Task
# ============================================================================


@router.get(
    "/{user_id}/tasks/{task_id}",
    response_model=TaskResponse,
    dependencies=[Depends(validate_user_id)]
)
async def get_task(
    user_id: int,
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
) -> TaskResponse:
    """Retrieve a specific task by ID."""
    task_repository = TaskRepository(session)

    task = task_repository.get_by_id(user_id, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskResponse(
        id=task.id,
        user_id=task.user_id,
        title=task.title,
        description=task.description,
        status=task.status,
    )


# ============================================================================
# User Story: Update Task (PUT - Full Replace)
# ============================================================================


@router.put(
    "/{user_id}/tasks/{task_id}",
    response_model=TaskResponse,
    dependencies=[Depends(validate_user_id)]
)
async def replace_task(
    user_id: int,
    task_id: int,
    task: TaskReplace,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
) -> TaskResponse:
    """Replace an entire task."""
    task_repository = TaskRepository(session)

    updated_task = task_repository.update(
        user_id=user_id,
        task_id=task_id,
        title=task.title,
        description=task.description,
        status=task.status,
    )
    return TaskResponse(
        id=updated_task.id,
        user_id=updated_task.user_id,
        title=updated_task.title,
        description=updated_task.description,
        status=updated_task.status,
    )


# ============================================================================
# User Story: Update Task (PATCH - Partial Update)
# ============================================================================


@router.patch(
    "/{user_id}/tasks/{task_id}",
    response_model=TaskResponse,
    dependencies=[Depends(validate_user_id)]
)
async def update_task(
    user_id: int,
    task_id: int,
    task: TaskUpdate,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
) -> TaskResponse:
    """Partially update a task."""
    task_repository = TaskRepository(session)

    updated_task = task_repository.update(
        user_id=user_id,
        task_id=task_id,
        title=task.title,
        description=task.description,
        status=task.status,
    )
    return TaskResponse(
        id=updated_task.id,
        user_id=updated_task.user_id,
        title=updated_task.title,
        description=updated_task.description,
        status=updated_task.status,
    )


# ============================================================================
# User Story: Delete Task
# ============================================================================


@router.delete(
    "/{user_id}/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(validate_user_id)]
)
async def delete_task(
    user_id: int,
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """Delete a task."""
    task_repository = TaskRepository(session)

    deleted = task_repository.delete(user_id, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return None


# ============================================================================
# User Story: Mark Task Complete
# ============================================================================


@router.patch(
    "/{user_id}/tasks/{task_id}/complete",
    response_model=TaskResponse,
    dependencies=[Depends(validate_user_id)]
)
async def mark_complete(
    user_id: int,
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
) -> TaskResponse:
    """Mark a task as complete."""
    task_repository = TaskRepository(session)

    updated_task = task_repository.mark_complete(user_id, task_id)
    return TaskResponse(
        id=updated_task.id,
        user_id=updated_task.user_id,
        title=updated_task.title,
        description=updated_task.description,
        status=updated_task.status,
    )


# ============================================================================
# User Story: Mark Task Incomplete
# ============================================================================


@router.patch(
    "/{user_id}/tasks/{task_id}/incomplete",
    response_model=TaskResponse,
    dependencies=[Depends(validate_user_id)]
)
async def mark_incomplete(
    user_id: int,
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
) -> TaskResponse:
    """Mark a task as incomplete."""
    task_repository = TaskRepository(session)

    updated_task = task_repository.mark_incomplete(user_id, task_id)
    return TaskResponse(
        id=updated_task.id,
        user_id=updated_task.user_id,
        title=updated_task.title,
        description=updated_task.description,
        status=updated_task.status,
    )
