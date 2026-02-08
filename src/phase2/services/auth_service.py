"""Authentication service for the Todo application."""

from datetime import datetime, timedelta
from typing import Optional
import os
from dotenv import load_dotenv
from jose import JWTError, jwt
from passlib.context import CryptContext

from ..models.user import User
from ..models.auth import RegisterRequest as UserCreate, LoginRequest as UserLogin
from ..utils.errors import AuthenticationError, ValidationError
from ..repository.user_repository import UserRepository

# Load environment variables
load_dotenv()

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT Configuration
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "your-super-secret-jwt-key-change-this-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7


class AuthService:
    """Service class for handling authentication operations."""
    
    def __init__(self, user_repository: UserRepository):
        self.user_repo = user_repository

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a plaintext password against a hashed password."""
        return pwd_context.verify(plain_password, hashed_password)

    def get_password_hash(self, password: str) -> str:
        """Generate a hash for the given password."""
        return pwd_context.hash(password)

    def authenticate_user(self, username_or_email: str, password: str) -> Optional[User]:
        """Authenticate a user by username/email and password."""
        user = self.user_repo.get_by_username_or_email(username_or_email)
        if not user or not self.verify_password(password, user.password_hash):
            return None
        return user

    def create_access_token(self, data: dict, expires_delta: Optional[timedelta] = None):
        """Create a new JWT access token."""
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        to_encode.update({"exp": expire, "type": "access"})
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt

    def create_refresh_token(self, user_id: int):
        """Create a new JWT refresh token."""
        to_encode = {"sub": str(user_id), "type": "refresh"}
        expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt

    def verify_token(self, token: str):
        """Verify and decode a JWT token."""
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id: str = payload.get("sub")
            token_type: str = payload.get("type", "access")
            if user_id is None:
                raise AuthenticationError("Could not validate credentials")
            return type('TokenData', (), {'sub': int(user_id), 'type': token_type})()
        except JWTError:
            raise AuthenticationError("Could not validate credentials")

    def register(self, user_data: UserCreate):
        """Register a new user."""
        # Check if user already exists
        existing_user = self.user_repo.get_by_username_or_email(user_data.username)
        if existing_user:
            raise ValidationError("Username already registered")
        
        existing_user = self.user_repo.get_by_username_or_email(user_data.email)
        if existing_user:
            raise ValidationError("Email already registered")
        
        # Hash the password
        hashed_password = self.get_password_hash(user_data.password)
        
        # Create the user
        user = User(
            username=user_data.username,
            email=user_data.email,
            password_hash=hashed_password
        )
        
        return self.user_repo.add(user.username, user.email, user_data.password)

    def login(self, login_data: UserLogin):
        """Login a user and return JWT tokens."""
        user = self.authenticate_user(login_data.username_or_email, login_data.password)
        if not user:
            raise AuthenticationError("Incorrect username or password")
        
        access_token = self.create_access_token(data={"sub": str(user.id)})
        refresh_token = self.create_refresh_token(user.id)
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }

    def refresh_access_token(self, refresh_token: str):
        """Refresh an access token using a refresh token."""
        try:
            payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
            token_type = payload.get("type")
            if token_type != "refresh":
                raise AuthenticationError("Invalid token type")
                
            user_id = int(payload.get("sub"))
            if user_id is None:
                raise AuthenticationError("Could not validate credentials")
                
            # Verify user still exists
            user = self.user_repo.get_by_id(user_id)
            if not user:
                raise AuthenticationError("User no longer exists")
                
            # Create new access token
            new_access_token = self.create_access_token(data={"sub": str(user.id)})
            
            return {
                "access_token": new_access_token,
                "token_type": "bearer"
            }
        except JWTError:
            raise AuthenticationError("Could not validate credentials")