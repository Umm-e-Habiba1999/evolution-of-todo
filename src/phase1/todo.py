#!/usr/bin/env python3
"""Todo List Application - Phase I.

A simple in-memory console-based todo list manager.
No persistence, databases, or web components.
"""

import sys

from .cli import (
    add_task_flow,
    delete_task_flow,
    display_goodbye,
    display_menu,
    display_tasks,
    display_welcome,
    format_error_empty_description,
    format_error_invalid_number,
    format_error_menu_range,
    format_error_not_found,
    format_success_add,
    format_success_complete,
    format_success_delete,
    format_success_incomplete,
    format_success_update,
    get_menu_choice,
    mark_complete_flow,
    mark_incomplete_flow,
    update_task_flow,
)
from .errors import EmptyInputError, InvalidIdFormatError
from .repository import TaskRepository


def main() -> int:
    """Main application entry point.

    Returns:
        Exit code (0 for success).
    """
    repository = TaskRepository()

    display_welcome()

    while True:
        display_menu()

        try:
            choice = get_menu_choice()
        except (EmptyInputError, InvalidIdFormatError) as e:
            print(format_error_menu_range())
            continue

        # Exit option
        if choice == 7:
            display_goodbye()
            return 0

        # Add Task
        if choice == 1:
            try:
                description = add_task_flow()
                task = repository.add(description)
                print(format_success_add(task.id))
            except EmptyInputError:
                print(format_error_empty_description())

        # View Tasks
        elif choice == 2:
            tasks = repository.get_all()
            display_tasks(tasks)

        # Update Task
        elif choice == 3:
            try:
                task_id, new_description = update_task_flow()
                repository.update(task_id, new_description)
                print(format_success_update())
            except EmptyInputError:
                print(format_error_empty_description())
            except ValueError:
                print(format_error_not_found(task_id))

        # Delete Task
        elif choice == 4:
            try:
                task_id = delete_task_flow()
                deleted = repository.delete(task_id)
                if deleted:
                    print(format_success_delete())
                else:
                    print(format_error_not_found(task_id))
            except (EmptyInputError, InvalidIdFormatError):
                print(format_error_invalid_number())

        # Mark Complete
        elif choice == 5:
            try:
                task_id = mark_complete_flow()
                repository.mark_complete(task_id)
                print(format_success_complete())
            except (EmptyInputError, InvalidIdFormatError):
                print(format_error_invalid_number())
            except ValueError:
                print(format_error_not_found(task_id))

        # Mark Incomplete
        elif choice == 6:
            try:
                task_id = mark_incomplete_flow()
                repository.mark_incomplete(task_id)
                print(format_success_incomplete())
            except (EmptyInputError, InvalidIdFormatError):
                print(format_error_invalid_number())
            except ValueError:
                print(format_error_not_found(task_id))


if __name__ == "__main__":
    sys.exit(main())
