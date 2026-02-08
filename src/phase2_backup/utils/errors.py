"""Custom exceptions for Phase II Todo application."""


class TodoError(Exception):
    """Base exception for all Todo-related errors."""
    pass


class ValidationError(TodoError):
    """Base exception for validation-related errors."""
    pass


class AuthenticationError(TodoError):
    """Exception for authentication-related errors."""
    pass


class NotFoundError(TodoError):
    """Base exception for resource not found errors."""
    pass


class TodoNotFoundError(NotFoundError):
    """Raised when a specific todo is not found."""
    pass


class UserNotFoundError(NotFoundError):
    """Raised when a user is not found."""
    pass


class DuplicateUserError(ValidationError):
    """Raised when attempting to create a user that already exists."""
    pass


class RepositoryError(TodoError):
    """Raised when repository operations fail."""
    pass


class ConcurrentModificationError(RepositoryError):
    """Raised when concurrent modification is detected."""
    pass


class UnauthorizedError(AuthenticationError):
    """Raised when user is not authorized to perform an action."""
    pass
