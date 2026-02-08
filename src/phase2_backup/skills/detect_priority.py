"""Skill: Detect Task Priority

Analyzes task text to determine priority level (High/Medium/Low) with reasoning.
This skill is designed to be reusable by other agents and the future chatbot.
"""

from typing import Dict, Literal, Optional
import re


def detect_task_priority(task_text: str, description: Optional[str] = None) -> Dict[str, str]:
    """Detect task priority based on task text and optional description.

    Args:
        task_text: Main task title
        description: Optional task description for additional context

    Returns:
        Dictionary with priority and reason

    Examples:
        >>> detect_task_priority("Complete Agentic AI Course")
        {"priority": "High", "reason": "Learning task with long-term value"}

        >>> detect_task_priority("Buy milk from store")
        {"priority": "Low", "reason": "Routine errand with immediate completion"}
    """
    if not task_text or not task_text.strip():
        return {"priority": "Medium", "reason": "Default priority for unspecified task"}

    text = f"{task_text} {description or ''}".lower().strip()
    words = text.split()

    # Priority indicators
    high_priority_indicators = {
        # Urgency words
        'urgent', 'critical', 'emergency', 'immediate', 'asap', 'soon',
        'deadline', 'due', 'today', 'tomorrow', 'urgent', 'crisis',

        # Important words
        'important', 'essential', 'vital', 'crucial', 'key', 'major',
        'significant', 'priority', 'mission', 'critical', 'emergency',

        # Professional/Work context
        'client', 'customer', 'meeting', 'presentation', 'report',
        'deadline', 'submission', 'launch', 'release', 'deployment',
        'security', 'bug', 'fix', 'repair', 'resolve',

        # Learning/Development
        'course', 'tutorial', 'learn', 'study', 'certification',
        'exam', 'test', 'interview', 'skill',

        # Financial
        'payment', 'invoice', 'bill', 'tax', 'refund', 'salary'
    }

    medium_priority_indicators = {
        # Planning/Preparation
        'plan', 'prepare', 'organize', 'arrange', 'schedule', 'coordinate',
        'research', 'investigate', 'analyze', 'review', 'check',

        # Maintenance
        'update', 'backup', 'maintain', 'clean', 'organize', 'file',
        'archive', 'document', 'record', 'log',

        # Communication
        'email', 'call', 'message', 'contact', 'respond', 'reply',
        'follow', 'up', 'meeting', 'discussion'
    }

    low_priority_indicators = {
        # Personal/Casual
        'watch', 'read', 'browse', 'explore', 'learn', 'try',
        'practice', 'experiment', 'play', 'relax', 'entertain',

        # Routine
        'buy', 'get', 'purchase', 'shop', 'grocery', 'errand',

        # Optional
        'maybe', 'later', 'sometime', 'eventually', 'when', 'if'
    }

    # Count indicators
    high_count = sum(1 for word in words if word in high_priority_indicators)
    medium_count = sum(1 for word in words if word in medium_priority_indicators)
    low_count = sum(1 for word in words if word in low_priority_indicators)

    # Check for urgency time indicators
    time_urgency = bool(re.search(r'\b(today|tomorrow|asap|urgent|deadline|due)\b', text))

    # Determine priority
    if high_count > medium_count and high_count > low_count:
        priority = "High"
        reason = _generate_high_priority_reason(text, high_count, time_urgency)
    elif medium_count > low_count:
        priority = "Medium"
        reason = _generate_medium_priority_reason(text, medium_count)
    else:
        priority = "Low"
        reason = _generate_low_priority_reason(text, low_count)

    return {"priority": priority, "reason": reason}


def _generate_high_priority_reason(text: str, count: int, time_urgency: bool) -> str:
    """Generate reason for high priority task."""
    if time_urgency:
        return "Time-sensitive task with urgent deadline or immediate requirement"
    elif any(word in text for word in ['client', 'customer', 'meeting', 'presentation']):
        return "Client-facing or professional commitment requiring attention"
    elif any(word in text for word in ['security', 'bug', 'fix', 'crisis']):
        return "Critical issue that could impact system or operations"
    elif any(word in text for word in ['payment', 'invoice', 'bill', 'tax']):
        return "Financial obligation with potential penalties"
    elif any(word in text for word in ['learn', 'study', 'course', 'exam', 'interview']):
        return "Learning task with long-term value and career impact"
    else:
        return f"Task contains {count} high-priority indicators requiring immediate attention"


def _generate_medium_priority_reason(text: str, count: int) -> str:
    """Generate reason for medium priority task."""
    if any(word in text for word in ['plan', 'prepare', 'organize', 'schedule']):
        return "Planning and preparation task for future activities"
    elif any(word in text for word in ['research', 'investigate', 'analyze', 'review']):
        return "Information gathering and analysis task"
    elif any(word in text for word in ['update', 'backup', 'maintain', 'clean']):
        return "Maintenance task to keep systems organized"
    elif any(word in text for word in ['email', 'call', 'message', 'contact']):
        return "Communication task requiring response or follow-up"
    else:
        return f"Task contains {count} medium-priority indicators for standard completion"


def _generate_low_priority_reason(text: str, count: int) -> str:
    """Generate reason for low priority task."""
    if any(word in text for word in ['watch', 'read', 'browse', 'explore']):
        return "Personal interest or entertainment task"
    elif any(word in text for word in ['buy', 'get', 'purchase', 'shop']):
        return "Routine errand with flexible timing"
    elif any(word in text for word in ['maybe', 'later', 'sometime', 'eventually']):
        return "Optional task with no immediate deadline"
    elif any(word in text for word in ['practice', 'experiment', 'play']):
        return "Skill development or experimentation task"
    else:
        return f"Task contains {count} low-priority indicators for optional completion"


def get_priority_weight(priority: str) -> int:
    """Get numerical weight for priority level.

    Args:
        priority: Priority level (High/Medium/Low)

    Returns:
        Numerical weight (High=3, Medium=2, Low=1)
    """
    weights = {"High": 3, "Medium": 2, "Low": 1}
    return weights.get(priority, 2)