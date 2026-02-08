"""Phase II Models Package."""

from .user import User
from .todo import Todo
from .auth import RegisterRequest, LoginRequest, UserResponse, LogoutRequest, MessageResponse
from .schemas import TaskCreate, TaskUpdate, TaskReplace, TaskResponse

# Call model rebuild functions to resolve forward references
from .user import model_rebuild as user_model_rebuild
from .todo import model_rebuild as todo_model_rebuild
user_model_rebuild()
todo_model_rebuild()

# Aliases for backward compatibility
UserCreate = RegisterRequest
UserLogin = LoginRequest

__all__ = [
    "User",
    "Todo",
    "UserCreate",
    "UserLogin",
    "RegisterRequest",
    "LoginRequest",
    "UserResponse",
    "LogoutRequest",
    "MessageResponse",
    "TaskCreate",
    "TaskUpdate",
    "TaskReplace",
    "TaskResponse"
]