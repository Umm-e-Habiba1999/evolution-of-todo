# """AI endpoints for Phase II Todo application.

# Provides direct access to AI intelligence features for testing and integration.
# """

# from fastapi import APIRouter, HTTPException
# from typing import Dict, Any

# from ..agents.task_agent import TaskIntelligenceAgent
# from ..ai.bonsai_client import get_bonsai_client

# router = APIRouter(prefix="/api/ai", tags=["ai"])


# @router.post("/enhance-task")
# async def enhance_task(
#     title: str,
#     description: str = ""
# ) -> Dict[str, Any]:
#     """Enhance a task title and get priority analysis.

#     Args:
#         title: Task title to enhance
#         description: Optional task description

#     Returns:
#         Enhanced task information with priority analysis
#     """
#     if not title or not title.strip():
#         raise HTTPException(
#             status_code=400,
#             detail="Task title is required"
#         )

#     agent = TaskIntelligenceAgent()
#     result = agent.process_task(title, description)

#     return {
#         "message": "Task enhanced successfully",
#         "data": result
#     }


# @router.post("/batch-enhance-tasks")
# async def batch_enhance_tasks(
#     tasks: list
# ) -> Dict[str, Any]:
#     """Enhance multiple tasks in batch.

#     Args:
#         tasks: List of tasks with title and optional description

#     Returns:
#         Enhanced task information for all tasks
#     """
#     if not tasks:
#         raise HTTPException(
#             status_code=400,
#             detail="At least one task is required"
#         )

#     agent = TaskIntelligenceAgent()
#     results = agent.batch_process_tasks(tasks)

#     return {
#         "message": f"Processed {len(tasks)} tasks",
#         "data": results
#     }


# @router.get("/agent-status")
# async def get_agent_status() -> Dict[str, Any]:
#     """Get status of the AI agents.

#     Returns:
#         Agent status information
#     """
#     bonsai_client = get_bonsai_client()
#     return bonsai_client.get_agent_status()


# @router.get("/processing-metrics")
# async def get_processing_metrics() -> Dict[str, Any]:
#     """Get metrics about task processing performance.

#     Returns:
#         Processing metrics
#     """
#     bonsai_client = get_bonsai_client()
#     return bonsai_client.get_processing_metrics()


# @router.get("/task-summary/{task_id}")
# async def get_task_summary(
#     task_id: int,
#     result: Dict[str, Any]
# ) -> str:
#     """Get a summary of a processed task.

#     Args:
#         task_id: Task identifier
#         result: Task processing result

#     Returns:
#         Human-readable task summary
#     """
#     agent = TaskIntelligenceAgent()
#     summary = agent.get_task_summary(result)

#     return {
#         "task_id": task_id,
#         "summary": summary
#     }







"""AI endpoints for Phase II Todo application using Hugging Face."""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
import os
import requests

router = APIRouter(prefix="/api/ai", tags=["ai"])

# Hugging Face API configuration
HF_API_URL = "https://api-inference.huggingface.co/models/gpt2"  # example model
HF_API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")  # set in .env.local


def query_huggingface(prompt: str) -> str:
    """Send prompt to Hugging Face model and get response."""
    if not HF_API_TOKEN:
        raise HTTPException(
            status_code=500, detail="Hugging Face API token not configured"
        )
    headers = {"Authorization": f"Bearer {HF_API_TOKEN}"}
    payload = {"inputs": prompt, "options": {"wait_for_model": True}}
    response = requests.post(HF_API_URL, headers=headers, json=payload, timeout=30)
    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail=f"Hugging Face API error: {response.text}",
        )
    result = response.json()
    if isinstance(result, list) and "generated_text" in result[0]:
        return result[0]["generated_text"]
    return str(result)


@router.post("/enhance-task")
async def enhance_task(title: str, description: str = "") -> Dict[str, Any]:
    """Enhance a task title and description using Hugging Face."""
    if not title.strip():
        raise HTTPException(status_code=400, detail="Task title is required")
    prompt = f"Improve this task title and description:\nTitle: {title}\nDescription: {description}"
    enhanced_text = query_huggingface(prompt)
    return {
        "message": "Task enhanced successfully",
        "data": {
            "original_title": title,
            "original_description": description,
            "enhanced_text": enhanced_text,
        },
    }


@router.post("/batch-enhance-tasks")
async def batch_enhance_tasks(tasks: List[Dict[str, str]]) -> Dict[str, Any]:
    """Enhance multiple tasks in batch using Hugging Face."""
    if not tasks:
        raise HTTPException(status_code=400, detail="At least one task is required")
    results = []
    for task in tasks:
        title = task.get("title", "")
        description = task.get("description", "")
        prompt = f"Improve this task title and description:\nTitle: {title}\nDescription: {description}"
        enhanced_text = query_huggingface(prompt)
        results.append({
            "original_title": title,
            "original_description": description,
            "enhanced_text": enhanced_text,
        })
    return {"message": f"Processed {len(tasks)} tasks", "data": results}


@router.get("/agent-status")
async def get_agent_status() -> Dict[str, Any]:
    """Get Hugging Face API availability status."""
    try:
        # Simple call to check API
        _ = query_huggingface("Hello")
        status = "Hugging Face API reachable"
    except Exception as e:
        status = f"Error: {str(e)}"
    return {"status": status}


@router.get("/task-summary/{task_id}")
async def get_task_summary(task_id: int, result: Dict[str, Any]) -> Dict[str, Any]:
    """Get a summary of a processed task using Hugging Face."""
    text_to_summarize = result.get("enhanced_text", "")
    if not text_to_summarize:
        return {"task_id": task_id, "summary": "No enhanced text available"}
    prompt = f"Summarize this task:\n{text_to_summarize}"
    summary = query_huggingface(prompt)
    return {"task_id": task_id, "summary": summary}
