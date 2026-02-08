#!/usr/bin/env python3
"""
Test script to verify the backend structure and imports.
"""

def test_imports():
    """Test that all modules can be imported without errors."""
    try:
        # Test main app import
        from main import app
        print("✓ Main app imported successfully")
        
        # Test models import
        from models import User, Todo, UserCreate, TodoCreate
        print("✓ Models imported successfully")
        
        # Test database import
        from db import get_session, create_tables
        print("✓ Database module imported successfully")
        
        # Test auth import
        from auth import get_current_user, create_access_token
        print("✓ Auth module imported successfully")
        
        # Test routes import
        from routes.auth import router as auth_router
        from routes.todos import router as todos_router
        print("✓ Routes imported successfully")
        
        # Test repository import
        from repository.user_repository import UserRepository
        from repository.todo_repository import TaskRepository
        print("✓ Repository modules imported successfully")
        
        # Test services import
        from services.auth_service import AuthService
        print("✓ Services imported successfully")
        
        print("\n🎉 All imports successful! Backend structure is correct.")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("Testing backend structure...")
    success = test_imports()
    
    if success:
        print("\n✅ Backend is ready for local testing!")
        print("\nTo run the backend locally:")
        print("cd backend")
        print("pip install -r requirements.txt")
        print("uvicorn main:app --reload --port 8000")
    else:
        print("\n❌ Backend structure has issues that need to be fixed.")