"""Authentication API endpoints for Phase II."""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from ..models.auth import (
    RegisterRequest,
    LoginRequest,
    UserResponse,
    LogoutRequest,
    MessageResponse,
)
from ..models.token import RefreshRequest, TokenResponse
from ..repository.user_repository import UserRepository
from ..services.auth_service import AuthService
from ..utils.errors import AuthenticationError, ValidationError


from sqlmodel import Session
from ..database import get_session

# Security scheme for JWT
security = HTTPBearer()

# Router with auth prefix
router = APIRouter(prefix="/api/auth", tags=["authentication"])


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: Session = Depends(get_session)
) -> int:
    """FastAPI dependency to get current authenticated user's ID."""
    user_repo = UserRepository(session)
    auth_service = AuthService(user_repo)

    token = credentials.credentials
    try:
        payload = auth_service.verify_token(token)
        if payload.type != "access":
            raise HTTPException(
                status_code=401,
                detail="Invalid token type"
            )
        return payload.sub
    except AuthenticationError as e:
        raise HTTPException(status_code=401, detail="Invalid credentials")


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    request: RegisterRequest,
    session: Session = Depends(get_session)
) -> UserResponse:
    """Register a new user account.

    Args:
        request: Registration request with username, email, password
        session: Database session

    Returns:
        Created user information (without password)

    Raises:
        HTTPException 409: Username or email already exists
        HTTPException 422: Validation error
    """
    user_repo = UserRepository(session)
    auth_service = AuthService(user_repo)

    try:
        user = auth_service.register(request)
        return UserResponse(
            id=user.id,
            username=user.username,
            email=user.email
        )
    except ValidationError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.post("/login", response_model=TokenResponse)
async def login(
    request: LoginRequest,
    session: Session = Depends(get_session)
):
    """Login and receive JWT access and refresh tokens."""
    user_repo = UserRepository(session)
    auth_service = AuthService(user_repo)

    try:
        tokens = auth_service.login(request)
        return tokens
    except AuthenticationError as e:
        raise HTTPException(status_code=401, detail="Invalid credentials")


@router.post("/refresh")
async def refresh(
    request: RefreshRequest,
    session: Session = Depends(get_session)
):
    """Refresh access token using refresh token."""
    user_repo = UserRepository(session)
    auth_service = AuthService(user_repo)

    try:
        tokens = auth_service.refresh_access_token(request.refresh_token)
        return tokens
    except AuthenticationError as e:
        raise HTTPException(status_code=401, detail="Invalid credentials")


@router.post("/logout", response_model=MessageResponse)
async def logout(request: LogoutRequest) -> MessageResponse:
    """Logout (client-side token cleanup)."""
    return MessageResponse(message="Successfully logged out")


@router.get("/verify")
async def verify_token(
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """Verify JWT token and return user info."""
    user_repo = UserRepository(session)
    user = user_repo.get_by_id(current_user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email
    }
