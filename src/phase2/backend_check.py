#!/usr/bin/env python3
"""
Simple test to check if the backend starts properly
"""
import sys
import traceback

print("Checking backend dependencies...")

# Test all imports needed by main.py
try:
    print("Testing contextlib import...")
    from contextlib import asynccontextmanager
    print("✓ contextlib imported")
except Exception as e:
    print(f"✗ contextlib import failed: {e}")
    sys.exit(1)

try:
    print("Testing fastapi imports...")
    from fastapi import FastAPI, Request
    from fastapi.middleware.cors import CORSMiddleware
    from fastapi.responses import JSONResponse, HTMLResponse
    print("✓ FastAPI imports successful")
except Exception as e:
    print(f"✗ FastAPI import failed: {e}")
    sys.exit(1)

try:
    print("Testing routes imports...")
    from routes.auth import router as auth_router
    from routes.todos import router as todos_router
    print("✓ Routes imports successful")
except Exception as e:
    print(f"✗ Routes import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

try:
    print("Testing repository imports...")
    from repository.todo_repository import TaskRepository
    from repository.user_repository import UserRepository
    print("✓ Repository imports successful")
except Exception as e:
    print(f"✗ Repository import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

try:
    print("Testing services imports...")
    from services.auth_service import AuthService
    print("✓ Services imports successful")
except Exception as e:
    print(f"✗ Services import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

try:
    print("Testing database imports...")
    from db import init_db, get_session
    print("✓ Database imports successful")
except Exception as e:
    print(f"✗ Database import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

try:
    print("Testing error imports...")
    from utils.errors import (
        TodoError,
        TodoNotFoundError,
        ValidationError,
        AuthenticationError,
    )
    print("✓ Error imports successful")
except Exception as e:
    print(f"✗ Error import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

try:
    print("Testing main app creation...")
    from main import app
    print(f"✓ Main app created successfully with {len(app.routes)} routes")
except Exception as e:
    print(f"✗ Main app creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n🎉 All imports successful! Backend is ready to run.")
print("\nTo start the server, run:")
print("cd backend")
print("uvicorn main:app --reload --port 8000")