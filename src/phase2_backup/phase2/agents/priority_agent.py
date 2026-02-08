"""Priority Agent

Sub-agent responsible for handling task priority detection logic.
This agent focuses solely on priority analysis and reasoning.
"""

from typing import Dict, Optional
from ..skills.detect_priority import detect_task_priority, get_priority_weight


class PriorityAgent:
    """Agent specialized in task priority detection and analysis."""

    def __init__(self):
        """Initialize the Priority Agent."""
        self.name = "Priority Agent"
        self.description = "Analyzes task text to determine priority level with reasoning"

    def analyze_priority(self, task_text: str, description: Optional[str] = None) -> Dict[str, str]:
        """Analyze task priority and provide detailed reasoning.

        Args:
            task_text: Main task title
            description: Optional task description

        Returns:
            Dictionary containing priority level and reasoning
        """
        try:
            result = detect_task_priority(task_text, description)

            # Add weight information
            result["weight"] = str(get_priority_weight(result["priority"]))

            # Add analysis details
            result["analysis"] = {
                "task_text": task_text,
                "description": description or "",
                "priority_level": result["priority"],
                "reasoning": result["reason"],
                "numerical_weight": get_priority_weight(result["priority"])
            }

            return result

        except Exception as e:
            # Fallback in case of analysis error
            return {
                "priority": "Medium",
                "reason": f"Priority analysis failed: {str(e)}. Using default priority.",
                "weight": "2",
                "analysis": {
                    "task_text": task_text,
                    "description": description or "",
                    "priority_level": "Medium",
                    "reasoning": "Error in priority analysis",
                    "numerical_weight": 2
                }
            }

    def compare_priorities(self, task1: Dict[str, str], task2: Dict[str, str]) -> str:
        """Compare priorities of two tasks.

        Args:
            task1: First task analysis result
            task2: Second task analysis result

        Returns:
            Comparison result
        """
        try:
            weight1 = int(task1.get("weight", "2"))
            weight2 = int(task2.get("weight", "2"))

            if weight1 > weight2:
                return f"{task1.get('priority')} > {task2.get('priority')} (Weight: {weight1} vs {weight2})"
            elif weight2 > weight1:
                return f"{task2.get('priority')} > {task1.get('priority')} (Weight: {weight2} vs {weight1})"
            else:
                return f"{task1.get('priority')} = {task2.get('priority')} (Weight: {weight1})"

        except Exception as e:
            return f"Comparison failed: {str(e)}"

    def get_priority_recommendations(self, priority: str) -> str:
        """Get recommendations based on priority level.

        Args:
            priority: Priority level (High/Medium/Low)

        Returns:
            Recommendation string
        """
        recommendations = {
            "High": "Complete this task immediately or schedule for today's top priority.",
            "Medium": "Schedule this task for this week. Don't let it accumulate.",
            "Low": "Complete this task when you have free time or batch with similar tasks."
        }

        return recommendations.get(priority, "Complete this task at your convenience.")