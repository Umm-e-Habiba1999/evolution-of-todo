#!/usr/bin/env python3
"""
Direct test of the auth service functionality to identify the error.
"""
import sys
sys.path.insert(0, 'src/phase2')

from sqlmodel import create_engine, Session
from src.phase2.models.user import User
from src.phase2.repository.user_repository import UserRepository
from src.phase2.services.auth_service import AuthService
from src.phase2.models.auth import RegisterRequest

# Create a temporary in-memory database for testing
engine = create_engine("sqlite:///:memory:")
User.metadata.create_all(engine)

# Create a session
session = Session(engine)

# Create repository and service instances
user_repo = UserRepository(session)
auth_service = AuthService(user_repo)

# Test the get_by_username_or_email method directly
try:
    print("Testing get_by_username_or_email method...")
    result = user_repo.get_by_username_or_email("nonexistent_user")
    print(f"Method call successful, result: {result}")
except Exception as e:
    print(f"Error calling get_by_username_or_email: {e}")
    import traceback
    traceback.print_exc()

# Test registration
try:
    print("\nTesting registration...")
    register_request = RegisterRequest(
        username="testuser123",
        email="test123@example.com",
        password="password123"
    )
    result = auth_service.register(register_request)
    print(f"Registration successful, result: {result}")
except Exception as e:
    print(f"Error during registration: {e}")
    import traceback
    traceback.print_exc()