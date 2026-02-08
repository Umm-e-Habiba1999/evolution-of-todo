"""Authentication models for Phase II Todo API."""

from pydantic import BaseModel, EmailStr


class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    username_or_email: str
    password: str

    class Config:
        from_attributes = True


class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True


class LogoutRequest(BaseModel):
    """Request model for logout endpoint."""
    token: str

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    """Response model for simple message responses."""
    message: str

    class Config:
        from_attributes = True