"""Custom exceptions for Phase II Todo application."""


class TodoError(Exception):
    """Base exception for all Todo-related errors."""
    pass


class ValidationError(TodoError):
    """Base exception for validation-related errors."""
    pass


class NotFoundError(TodoError):
    """Base exception for resource not found errors."""
    pass


class TodoNotFoundError(NotFoundError):
    """Raised when a specific todo is not found."""
    pass


class RepositoryError(TodoError):
    """Raised when repository operations fail."""
    pass


class ConcurrentModificationError(RepositoryError):
    """Raised when concurrent modification is detected."""
    pass
