"""Token schemas for Phase II authentication."""

from pydantic import BaseModel
from typing import Optional


class TokenData(BaseModel):
    """JWT token payload data."""
    user_id: int
    token_type: str = "access"


class TokenPayload(BaseModel):
    """Decoded JWT token payload."""
    sub: int  # user_id
    type: str  # "access" or "refresh"
    exp: int  # expiration timestamp


class TokenResponse(BaseModel):
    """Response containing JWT tokens."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int = 900  # 15 minutes in seconds (900 seconds)


class RefreshRequest(BaseModel):
    """Request body for token refresh."""
    refresh_token: str
