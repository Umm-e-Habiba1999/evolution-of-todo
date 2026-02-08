"""AI endpoints for Phase II Todo application.

Provides direct access to AI intelligence features for testing and integration.
"""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any

from ..agents.task_agent import TaskIntelligenceAgent
from ..ai.bonsai_client import get_bonsai_client

router = APIRouter(prefix="/api/ai", tags=["ai"])


@router.post("/enhance-task")
async def enhance_task(
    title: str,
    description: str = ""
) -> Dict[str, Any]:
    """Enhance a task title and get priority analysis.

    Args:
        title: Task title to enhance
        description: Optional task description

    Returns:
        Enhanced task information with priority analysis
    """
    if not title or not title.strip():
        raise HTTPException(
            status_code=400,
            detail="Task title is required"
        )

    agent = TaskIntelligenceAgent()
    result = agent.process_task(title, description)

    return {
        "message": "Task enhanced successfully",
        "data": result
    }


@router.post("/batch-enhance-tasks")
async def batch_enhance_tasks(
    tasks: list
) -> Dict[str, Any]:
    """Enhance multiple tasks in batch.

    Args:
        tasks: List of tasks with title and optional description

    Returns:
        Enhanced task information for all tasks
    """
    if not tasks:
        raise HTTPException(
            status_code=400,
            detail="At least one task is required"
        )

    agent = TaskIntelligenceAgent()
    results = agent.batch_process_tasks(tasks)

    return {
        "message": f"Processed {len(tasks)} tasks",
        "data": results
    }


@router.get("/agent-status")
async def get_agent_status() -> Dict[str, Any]:
    """Get status of the AI agents.

    Returns:
        Agent status information
    """
    bonsai_client = get_bonsai_client()
    return bonsai_client.get_agent_status()


@router.get("/processing-metrics")
async def get_processing_metrics() -> Dict[str, Any]:
    """Get metrics about task processing performance.

    Returns:
        Processing metrics
    """
    bonsai_client = get_bonsai_client()
    return bonsai_client.get_processing_metrics()


@router.get("/task-summary/{task_id}")
async def get_task_summary(
    task_id: int,
    result: Dict[str, Any]
) -> str:
    """Get a summary of a processed task.

    Args:
        task_id: Task identifier
        result: Task processing result

    Returns:
        Human-readable task summary
    """
    agent = TaskIntelligenceAgent()
    summary = agent.get_task_summary(result)

    return {
        "task_id": task_id,
        "summary": summary
    }