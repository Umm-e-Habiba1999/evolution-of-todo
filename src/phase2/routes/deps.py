"""JWT authentication dependency for FastAPI."""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from repository.user_repository import UserRepository
from services.auth_service import AuthService, JWT_SECRET_KEY, JWT_ALGORITHM
from utils.errors import AuthenticationError
from jose import JWTError, jwt


# Initialize repository and service (singleton pattern)
_user_repository = None
_auth_service = None


def get_user_repository() -> UserRepository:
    """Get or create user repository singleton."""
    global _user_repository
    if _user_repository is None:
        _user_repository = UserRepository()
    return _user_repository


def get_auth_service() -> AuthService:
    """Get or create auth service singleton."""
    global _auth_service
    if _auth_service is None:
        _auth_service = AuthService(get_user_repository())
    return _auth_service


# Security scheme
security = HTTPBearer()


async def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> int:
    """FastAPI dependency to get current authenticated user's ID.

    This dependency extracts and validates the JWT Bearer token from the
    Authorization header and returns the user_id embedded in the token.

    Args:
        credentials: HTTP Bearer credentials from Authorization header

    Returns:
        User ID from valid JWT token

    Raises:
        HTTPException 401: Invalid or expired token
    """
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            JWT_SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )

        user_id_str: str = payload.get("sub")
        try:
            user_id: int = int(user_id_str)
        except (ValueError, TypeError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid user ID in token"
            )
        token_type: str = payload.get("type")

        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload"
            )

        if token_type != "access":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type"
            )

        return user_id

    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid or expired token: {str(e)}"
        )


async def get_optional_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(HTTPBearer(auto_error=False))
) -> int | None:
    """FastAPI dependency to optionally get authenticated user's ID.

    Unlike get_current_user_id, this does not raise an exception if
    no credentials are provided. Returns None instead.

    Args:
        credentials: Optional HTTP Bearer credentials

    Returns:
        User ID if authenticated, None otherwise
    """
    if credentials is None:
        return None

    try:
        return await get_current_user_id(credentials)
    except HTTPException:
        return None


class UserIdPathValidator:
    """Validator to ensure path user_id matches authenticated user.

    This is used as a dependency in routes that require the path user_id
    to match the authenticated user's ID.
    """

    def __init__(self, allow_self: bool = True):
        """Initialize validator.

        Args:
            allow_self: If True, allows path user_id to match authenticated user
        """
        self.allow_self = allow_self

    async def __call__(
        self,
        user_id: int,
        current_user_id: int = Depends(get_current_user_id)
    ) -> int:
        """Validate that path user_id matches authenticated user.

        Args:
            user_id: User ID from path parameter
            current_user_id: Authenticated user's ID from token

        Returns:
            Validated user_id

        Raises:
            HTTPException 404: If user_id doesn't match current user
        """
        if self.allow_self and user_id == current_user_id:
            return user_id

        # For security, return 404 (not 403) to avoid revealing resource existence
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )


# Convenience instance
validate_user_id = UserIdPathValidator()
