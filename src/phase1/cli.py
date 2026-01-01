"""CLI interaction module for the Todo List application.

Handles all user input/output, input validation, and display formatting.
"""

from typing import List, Optional

from .errors import EmptyInputError, InvalidIdFormatError, NotFoundError


def display_welcome() -> None:
    """Display the welcome message."""
    print("=== TODO LIST ===")


def display_goodbye() -> None:
    """Display the goodbye message."""
    print("Goodbye!")


def display_menu() -> None:
    """Display the main menu options."""
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("6. Mark Incomplete")
    print("7. Exit")
    print()


def get_menu_choice() -> int:
    """Get and validate menu choice from user.

    Returns:
        The validated menu choice (1-7).

    Raises:
        InvalidIdFormatError: If input is not a valid integer.
        EmptyInputError: If input is empty.
    """
    choice_str = input("Enter your choice (1-7): ").strip()
    if not choice_str:
        raise EmptyInputError("Menu choice cannot be empty.")

    try:
        choice = int(choice_str)
        if choice < 1 or choice > 7:
            raise ValueError("Choice out of range")
        return choice
    except ValueError:
        raise InvalidIdFormatError("Please enter a number between 1 and 7.")


def get_description_input() -> str:
    """Get and validate task description from user.

    Returns:
        The validated description string.

    Raises:
        EmptyInputError: If input is empty.
    """
    description = input("Enter task description: ").strip()
    if not description:
        raise EmptyInputError("Description cannot be empty.")
    return description


def get_task_id_input() -> int:
    """Get and validate task ID from user.

    Returns:
        The validated task ID integer.

    Raises:
        InvalidIdFormatError: If input is not a valid integer.
        EmptyInputError: If input is empty.
    """
    id_str = input("Enter task ID: ").strip()
    if not id_str:
        raise EmptyInputError("Task ID cannot be empty.")

    try:
        return int(id_str)
    except ValueError:
        raise InvalidIdFormatError("Please enter a valid number.")


def format_task(task_id: int, description: str, completed: bool) -> str:
    """Format a single task for display.

    Args:
        task_id: The task's unique ID.
        description: The task's description.
        completed: Whether the task is complete.

    Returns:
        Formatted string like "[1] [ ] Buy groceries"
    """
    status = "[X]" if completed else "[ ]"
    # Truncate description if > 50 characters
    if len(description) > 50:
        description = description[:47] + "..."
    return f"[{task_id}] {status} {description}"


def format_task_list(tasks: List) -> str:
    """Format all tasks for display.

    Args:
        tasks: List of Task objects.

    Returns:
        Formatted string with all tasks.
    """
    if not tasks:
        return "No tasks yet. Add one to get started!"

    lines = ["=== TASKS ==="]
    for task in tasks:
        lines.append(format_task(task.id, task.description, task.completed))
    lines.append("")
    lines.append(f"{len(tasks)} tasks total")
    return "\n".join(lines)


def display_tasks(tasks: List) -> None:
    """Display all tasks or empty list message.

    Args:
        tasks: List of Task objects.
    """
    print(format_task_list(tasks))


def add_task_flow() -> str:
    """Handle the add task user interaction.

    Returns:
        The validated description from user.
    """
    return get_description_input()


def update_task_flow() -> tuple:
    """Handle the update task user interaction.

    Returns:
        Tuple of (task_id, new_description).
    """
    task_id = get_task_id_input()
    new_description = get_description_input()
    return task_id, new_description


def delete_task_flow() -> int:
    """Handle the delete task user interaction.

    Returns:
        The task ID to delete.
    """
    return get_task_id_input()


def mark_complete_flow() -> int:
    """Handle the mark complete user interaction.

    Returns:
        The task ID to mark complete.
    """
    return get_task_id_input()


def mark_incomplete_flow() -> int:
    """Handle the mark incomplete user interaction.

    Returns:
        The task ID to mark incomplete.
    """
    return get_task_id_input()


def format_success_add(task_id: int) -> str:
    """Format success message for adding a task.

    Args:
        task_id: The ID of the newly added task.

    Returns:
        Success message string.
    """
    return f"Task added successfully! (ID: {task_id})"


def format_success_delete() -> str:
    """Format success message for deleting a task.

    Returns:
        Success message string.
    """
    return "Task deleted successfully!"


def format_success_complete() -> str:
    """Format success message for marking complete.

    Returns:
        Success message string.
    """
    return "Task marked as complete!"


def format_success_incomplete() -> str:
    """Format success message for marking incomplete.

    Returns:
        Success message string.
    """
    return "Task marked as incomplete!"


def format_success_update() -> str:
    """Format success message for updating a task.

    Returns:
        Success message string.
    """
    return "Task updated successfully!"


def format_error_not_found(task_id: int) -> str:
    """Format error message for non-existent task ID.

    Args:
        task_id: The ID that was not found.

    Returns:
        Error message string.
    """
    return f"Error: No task found with ID {task_id}."


def format_error_invalid_number() -> str:
    """Format error message for invalid number input.

    Returns:
        Error message string.
    """
    return "Error: Please enter a valid number."


def format_error_empty_description() -> str:
    """Format error message for empty description.

    Returns:
        Error message string.
    """
    return "Error: Description cannot be empty."


def format_error_menu_range() -> str:
    """Format error message for menu choice out of range.

    Returns:
        Error message string.
    """
    return "Error: Please enter a number between 1 and 7."
