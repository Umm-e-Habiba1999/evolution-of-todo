"""Custom exceptions for the Todo List application."""


class TodoError(Exception):
    """Base exception for all todo-related errors."""
    pass


class ValidationError(TodoError):
    """Raised when user input validation fails."""
    pass


class EmptyInputError(ValidationError):
    """Raised when user provides empty input where it's not allowed."""
    pass


class InvalidIdFormatError(ValidationError):
    """Raised when user input cannot be parsed as a valid ID."""
    pass


class NotFoundError(TodoError):
    """Raised when a requested resource is not found."""
    pass
