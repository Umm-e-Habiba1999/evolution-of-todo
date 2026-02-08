"""Authentication request/response schemas for Phase II."""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class RegisterRequest(BaseModel):
    """Request body for user registration."""
    username: str = Field(
        ...,
        min_length=3,
        max_length=50,
        pattern=r"^[a-zA-Z0-9_]+$",
        description="Username (3-50 chars, alphanumeric with underscores)"
    )
    email: EmailStr = Field(..., description="Valid email address")
    password: str = Field(..., min_length=6, description="Password (min 6 chars)")


class LoginRequest(BaseModel):
    """Request body for user login."""
    username_or_email: str = Field(..., description="Username or email address")
    password: str = Field(..., description="User password")


class UserResponse(BaseModel):
    """Response containing user information (no password)."""
    id: int
    username: str
    email: str

    model_config = {"from_attributes": True}


class LogoutRequest(BaseModel):
    """Request body for logout."""
    refresh_token: str


class MessageResponse(BaseModel):
    """Generic message response."""
    message: str
