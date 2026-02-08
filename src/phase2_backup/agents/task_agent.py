"""Task Intelligence Agent

Main agent that combines multiple skills to provide intelligent task processing.
This is the single entry point for task intelligence functionality.
"""

from typing import Dict, Optional, Any
from ..skills.improve_title import improve_task_title, is_meaningful_title
from ..skills.detect_priority import detect_task_priority, get_priority_weight
from ..agents.priority_agent import PriorityAgent


class TaskIntelligenceAgent:
    """Main agent for intelligent task processing.

    Combines title improvement and priority detection skills to provide
    comprehensive task intelligence. This agent is stateless and reusable.
    """

    def __init__(self):
        """Initialize the Task Intelligence Agent."""
        self.name = "Task Intelligence Agent"
        self.description = "Provides intelligent task processing including title improvement and priority detection"
        self.priority_agent = PriorityAgent()

    def process_task(self, title: str, description: Optional[str] = None) -> Dict[str, Any]:
        """Process a task with full intelligence analysis.

        Args:
            title: Original task title
            description: Optional task description

        Returns:
            Complete task intelligence analysis
        """
        try:
            # Step 1: Improve title quality
            improved_title = self._improve_title(title)

            # Step 2: Detect priority
            priority_result = self.priority_agent.analyze_priority(improved_title, description)

            # Step 3: Generate comprehensive analysis
            result = {
                "original_title": title,
                "improved_title": improved_title,
                "title_improved": title.strip().lower() != improved_title.strip().lower(),
                "priority": priority_result,
                "recommendations": self.priority_agent.get_priority_recommendations(priority_result["priority"]),
                "metadata": {
                    "processing_agent": self.name,
                    "timestamp": self._get_timestamp(),
                    "title_quality": "meaningful" if is_meaningful_title(improved_title) else "needs_improvement",
                    "priority_weight": int(priority_result["weight"]),
                    "description_length": len(description or "")
                }
            }

            return result

        except Exception as e:
            # Fallback in case of processing error
            return self._get_fallback_result(title, str(e))

    def _improve_title(self, title: str) -> str:
        """Improve task title using the title improvement skill."""
        try:
            return improve_task_title(title)
        except Exception:
            # Return original title if improvement fails
            return title.strip().title()

    def _get_timestamp(self) -> str:
        """Get current timestamp for metadata."""
        from datetime import datetime
        return datetime.now().isoformat()

    def _get_fallback_result(self, title: str, error: str) -> Dict[str, Any]:
        """Generate fallback result when processing fails."""
        return {
            "original_title": title,
            "improved_title": title.strip().title(),
            "title_improved": False,
            "priority": {
                "priority": "Medium",
                "reason": f"Processing failed: {error}. Using default values.",
                "weight": "2",
                "analysis": {
                    "task_text": title,
                    "description": "",
                    "priority_level": "Medium",
                    "reasoning": "Fallback due to processing error",
                    "numerical_weight": 2
                }
            },
            "recommendations": "Complete this task at your convenience.",
            "metadata": {
                "processing_agent": self.name,
                "timestamp": self._get_timestamp(),
                "title_quality": "fallback",
                "priority_weight": 2,
                "description_length": 0,
                "error": error
            }
        }

    def batch_process_tasks(self, tasks: list) -> list:
        """Process multiple tasks in batch.

        Args:
            tasks: List of tasks with title and optional description

        Returns:
            List of processed task results
        """
        results = []

        for task in tasks:
            if isinstance(task, dict) and "title" in task:
                result = self.process_task(
                    task["title"],
                    task.get("description")
                )
                results.append(result)
            else:
                # Handle invalid task format
                results.append({
                    "error": "Invalid task format. Expected dict with 'title' key.",
                    "task": task
                })

        return results

    def get_task_summary(self, result: Dict[str, Any]) -> str:
        """Get a summary of the processed task.

        Args:
            result: Task processing result

        Returns:
            Human-readable summary
        """
        try:
            original = result["original_title"]
            improved = result["improved_title"]
            priority = result["priority"]["priority"]
            reason = result["priority"]["reason"]
            rec = result["recommendations"]

            summary = f"""
Task Intelligence Summary:
- Original: {original}
- Improved: {improved}
- Priority: {priority} ({result['priority']['weight']}/3)
- Reason: {reason}
- Recommendation: {rec}
- Quality: {result['metadata']['title_quality']}
            """.strip()

            return summary

        except Exception as e:
            return f"Summary generation failed: {str(e)}"


def create_task_agent() -> TaskIntelligenceAgent:
    """Factory function to create a Task Intelligence Agent.

    Returns:
        Configured Task Intelligence Agent instance
    """
    return TaskIntelligenceAgent()