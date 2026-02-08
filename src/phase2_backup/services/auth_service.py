"""Authentication service for Phase II."""

import time
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt

from ..models.user import User
from ..models.token import TokenResponse, TokenPayload
from ..models.auth import RegisterRequest, LoginRequest
from ..repository.user_repository import UserRepository
from ..utils.errors import ValidationError, AuthenticationError


import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration - In production, use environment variables
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "hackathon-secret-key-change-in-production")
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 15  # 15 minutes  # 15 minutes
REFRESH_TOKEN_EXPIRE_DAYS = 7  # 7 days  # 7 days


class AuthService:
    """Service for authentication operations."""

    def __init__(self, user_repository: UserRepository) -> None:
        """Initialize auth service with user repository.

        Args:
            user_repository: User repository instance
        """
        self._repo = user_repository

    def register(self, request: RegisterRequest) -> User:
        """Register a new user.

        Args:
            request: Registration request with username, email, password

        Returns:
            Created User (without password hash)

        Raises:
            ValidationError: If username or email already exists
        """
        # Check for duplicates
        if self._repo.username_exists(request.username):
            raise ValidationError(f"Username '{request.username}' is already taken")

        if self._repo.email_exists(request.email):
            raise ValidationError(f"Email '{request.email}' is already registered")

        # Create user
        user = self._repo.add(
            username=request.username,
            email=request.email,
            password=request.password
        )

        return user

    def login(self, request: LoginRequest) -> TokenResponse:
        """Authenticate user and return JWT tokens.

        Args:
            request: Login request with username/email and password

        Returns:
            TokenResponse with access and refresh tokens

        Raises:
            AuthenticationError: If credentials are invalid
        """
        # Find user by username or email
        user = self._repo.get_by_username(request.username_or_email)
        if user is None:
            user = self._repo.get_by_email(request.username_or_email)

        if user is None:
            raise AuthenticationError("Invalid username/email or password")

        # Verify password
        if not self._repo.verify_password(request.password, user.password_hash):
            raise AuthenticationError("Invalid username/email or password")

        # Generate tokens
        access_token = self._create_access_token(user.id)
        refresh_token = self._create_refresh_token(user.id)

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )

    def refresh_access_token(self, refresh_token: str) -> TokenResponse:
        """Refresh access token using refresh token.

        Args:
            refresh_token: Valid refresh token

        Returns:
            TokenResponse with new access token

        Raises:
            AuthenticationError: If refresh token is invalid or expired
        """
        try:
            payload = jwt.decode(
                refresh_token,
                JWT_SECRET_KEY,
                algorithms=[JWT_ALGORITHM]
            )

            if payload.get("type") != "refresh":
                raise AuthenticationError("Invalid token type")

            user_id_str = payload.get("sub")
            if user_id_str is None:
                raise AuthenticationError("Invalid token payload")
            user_id = int(user_id_str)

        except JWTError as e:
            raise AuthenticationError(f"Invalid or expired refresh token: {str(e)}")

        # Verify user still exists
        user = self._repo.get_by_id(user_id)
        if user is None:
            raise AuthenticationError("User not found")

        # Generate new access token
        new_access_token = self._create_access_token(user_id)

        return TokenResponse(
            access_token=new_access_token,
            refresh_token=refresh_token,  # Reuse refresh token
            token_type="bearer",
            expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )

    def verify_token(self, token: str) -> TokenPayload:
        """Verify and decode a JWT token.

        Args:
            token: JWT token to verify

        Returns:
            TokenPayload with decoded data

        Raises:
            AuthenticationError: If token is invalid or expired
        """
        try:
            payload = jwt.decode(
                token,
                JWT_SECRET_KEY,
                algorithms=[JWT_ALGORITHM]
            )

            user_id_str = payload.get("sub")
            token_type: str = payload.get("type", "access")
            exp: int = payload.get("exp")

            if user_id_str is None:
                raise AuthenticationError("Invalid token payload")

            user_id = int(user_id_str)
            return TokenPayload(
                sub=user_id,
                type=token_type,
                exp=exp
            )

        except JWTError as e:
            raise AuthenticationError(f"Invalid or expired token: {str(e)}")

    def get_user_by_token(self, token: str) -> Optional[User]:
        """Get user from JWT token.

        Args:
            token: JWT access token

        Returns:
            User if found and token is valid, None otherwise
        """
        try:
            payload = self.verify_token(token)
            if payload.type != "access":
                return None
            return self._repo.get_by_id(payload.sub)
        except AuthenticationError:
            return None

    def _create_access_token(self, user_id: int) -> str:
        """Create JWT access token."""
        exp = int(time.time() + (ACCESS_TOKEN_EXPIRE_MINUTES * 60))  # 15 minutes
        payload = {
            "sub": str(user_id),
            "type": "access",
            "exp": exp
        }
        return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)

    def _create_refresh_token(self, user_id: int) -> str:
        """Create JWT refresh token."""
        exp = int(time.time() + (REFRESH_TOKEN_EXPIRE_DAYS * 24 * 3600))
        payload = {
            "sub": str(user_id),
            "type": "refresh",
            "exp": exp
        }
        return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
