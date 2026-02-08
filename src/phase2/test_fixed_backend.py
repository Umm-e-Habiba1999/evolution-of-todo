#!/usr/bin/env python3
"""
Test script to verify the backend structure and imports.
"""

def test_imports():
    """Test that all modules can be imported without errors."""
    print("Testing backend imports...")
    
    try:
        print("Testing models import...")
        from models.auth import RegisterRequest
        from models.schemas import TaskCreate
        print("✓ Models imported successfully")
        
        print("Testing routes import...")
        from routes.auth import router as auth_router
        from routes.todos import router as todos_router
        print("✓ Routes imported successfully")
        
        print("Testing repository import...")
        from repository.user_repository import UserRepository
        from repository.todo_repository import TaskRepository
        print("✓ Repository modules imported successfully")
        
        print("Testing services import...")
        from services.auth_service import AuthService
        print("✓ Services imported successfully")
        
        print("Testing database import...")
        from db import get_session, init_db
        print("✓ Database module imported successfully")
        
        print("Testing main app import...")
        from main import app
        print("✓ Main app imported successfully")
        
        print("\n🎉 All imports successful! Backend structure is correct.")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        import traceback
        traceback.print_exc()
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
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