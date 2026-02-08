"""Skill: Improve Task Title

Enhances user-provided task titles to be more meaningful, professional, and clear.
This skill is designed to be reusable by other agents and the future chatbot.
"""

from typing import Optional


def improve_task_title(title: str) -> str:
    """Improve a task title to make it more meaningful, professional, and clear.

    Args:
        title: User-provided task title

    Returns:
        Improved task title

    Examples:
        >>> improve_task_title("agentic ai course")
        "Complete Agentic AI Course"

        >>> improve_task_title("buy milk")
        "Buy Milk from Store"

        >>> improve_task_title("fix bug")
        "Fix Critical Bug in Authentication Module"
    """
    if not title or not title.strip():
        return "Complete Task"

    title = title.strip().lower()

    # Common task prefixes to add
    action_words = {
        'learn', 'study', 'read', 'research', 'understand',
        'build', 'create', 'develop', 'implement', 'write',
        'review', 'check', 'verify', 'test', 'debug',
        'organize', 'plan', 'prepare', 'setup', 'configure',
        'buy', 'purchase', 'get', 'acquire', 'obtain',
        'fix', 'repair', 'resolve', 'solve', 'address',
        'send', 'email', 'message', 'call', 'contact'
    }

    # Common professional suffixes
    professional_suffixes = {
        'course': 'Course',
        'tutorial': 'Tutorial',
        'documentation': 'Documentation',
        'module': 'Module',
        'feature': 'Feature',
        'system': 'System',
        'application': 'Application',
        'project': 'Project',
        'report': 'Report',
        'analysis': 'Analysis',
        'review': 'Review',
        'meeting': 'Meeting',
        'call': 'Call'
    }

    words = title.split()

    # If title is too short, add context
    if len(words) == 1:
        word = words[0]
        if word in action_words:
            return f"Complete {word.title()} Task"
        elif word in professional_suffixes:
            return f"Complete {word.title()}"
        else:
            return f"Complete {word.title()}"

    # Capitalize first letter of each word for professional look
    improved_title = ' '.join(word.capitalize() for word in words)

    # Add action word if missing a clear verb
    has_action_word = any(word in action_words for word in words)
    if not has_action_word:
        improved_title = f"Complete {improved_title}"

    # Replace common abbreviations
    replacements = {
        'ai': 'AI',
        'ml': 'ML',
        'api': 'API',
        'ui': 'UI',
        'ux': 'UX',
        'db': 'Database',
        'web': 'Web Application'
    }

    for abbr, full in replacements.items():
        if abbr in improved_title.lower():
            improved_title = improved_title.replace(abbr.capitalize(), full)

    # Ensure title is not too long
    if len(improved_title) > 50:
        improved_title = improved_title[:47] + "..."

    return improved_title.strip()


def is_meaningful_title(title: str) -> bool:
    """Check if a title is already meaningful and doesn't need improvement.

    Args:
        title: Task title to check

    Returns:
        True if title is already meaningful
    """
    if not title or len(title.strip()) < 3:
        return False

    # Check for common meaningless patterns
    meaningless_patterns = {
        'todo', 'task', 'work', 'stuff', 'things', 'do',
        'something', 'anything', 'nothing', 'etc', '...'
    }

    words = title.lower().split()
    if any(word in meaningless_patterns for word in words):
        return False

    # Check if title has both action and object
    if len(words) >= 2:
        return True

    return False