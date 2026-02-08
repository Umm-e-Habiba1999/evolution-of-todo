"""Database repository for User entities using SQLModel."""

from typing import List, Optional
from passlib.context import CryptContext
from datetime import datetime
from sqlmodel import Session, select

from ..models.user import User


# Password hashing context using bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserRepository:
    """Database repository for User CRUD operations with authentication."""

    def __init__(self, session: Session) -> None:
        """Initialize repository with database session.

        Args:
            session: SQLModel session
        """
        self._session = session

    def hash_password(self, password: str) -> str:
        """Hash a password using bcrypt."""
        return pwd_context.hash(password)

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a password against a hash."""
        return pwd_context.verify(plain_password, hashed_password)

    def add(self, username: str, email: str, password: str) -> User:
        """Add a new user with hashed password."""
        password_hash = self.hash_password(password)
        user = User(
            username=username,
            email=email,
            password_hash=password_hash
        )
        self._session.add(user)
        self._session.commit()
        self._session.refresh(user)
        return user

    def get_by_username(self, username: str) -> Optional[User]:
        """Find user by username."""
        statement = select(User).where(User.username == username)
        return self._session.exec(statement).first()

    def get_by_email(self, email: str) -> Optional[User]:
        """Find user by email."""
        statement = select(User).where(User.email == email)
        return self._session.exec(statement).first()

    def get_by_username_or_email(self, username_or_email: str) -> Optional[User]:
        """Find user by username or email."""
        # First try to find by username
        statement = select(User).where(User.username == username_or_email)
        user = self._session.exec(statement).first()
        if user:
            return user

        # Then try to find by email
        statement = select(User).where(User.email == username_or_email)
        return self._session.exec(statement).first()

    def get_by_id(self, user_id: int) -> Optional[User]:
        """Find user by ID."""
        return self._session.get(User, user_id)

    def get_all(self) -> List[User]:
        """Retrieve all users."""
        statement = select(User)
        return list(self._session.exec(statement).all())

    def username_exists(self, username: str) -> bool:
        """Check if username already exists."""
        return self.get_by_username(username) is not None

    def email_exists(self, email: str) -> bool:
        """Check if email already exists."""
        return self.get_by_email(email) is not None
