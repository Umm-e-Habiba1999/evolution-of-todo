#!/usr/bin/env python3
"""Setup and run script for the Todo App backend with CORS configuration."""

import os
import sys
import subprocess
import threading
import time
from pathlib import Path

def setup_environment():
    """Setup environment variables and check dependencies."""
    print("Setting up environment...")

    # Add the src directory to the Python path
    src_dir = Path(__file__).parent / "src"
    sys.path.insert(0, str(src_dir))

    # Set default environment variables if not present
    if not os.getenv('JWT_SECRET_KEY'):
        os.environ['JWT_SECRET_KEY'] = 'your-super-secret-jwt-key-change-this-in-production'

    if not os.getenv('DATABASE_URL'):
        os.environ['DATABASE_URL'] = 'sqlite:///./todo_app.db'

def check_dependencies():
    """Check if required packages are installed."""
    print("Checking dependencies...")

    try:
        import fastapi
        import uvicorn
        import sqlmodel
        import python_jose
        import passlib
        import bcrypt
        import email_validator
        print("All required packages are installed.")
    except ImportError as e:
        print(f"Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)

def setup_cors():
    """Import and configure CORS for the application."""
    print("Setting up CORS middleware...")

    # Import the app and add CORS middleware
    from phase2.main import app
    from fastapi.middleware.cors import CORSMiddleware

    # Remove existing middleware if any
    app.user_middleware = []

    # Add CORS middleware with appropriate settings
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
            "http://localhost:3001",
            "http://localhost:8000",
            "http://127.0.0.1:3000",
            "http://127.0.0.1:8000",
            "*",  # For development only
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    print("CORS middleware configured.")

def run_backend():
    """Run the FastAPI backend server."""
    print("Starting backend server on http://localhost:8000...")

    setup_environment()
    check_dependencies()
    setup_cors()

    # Import the app after setting up CORS
    from phase2.main import app

    import uvicorn

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=False,  # Disable reload for production, but can be enabled for development
        log_level="info"
    )

def run_frontend():
    """Run the Next.js frontend server."""
    print("Starting frontend server...")

    frontend_dir = Path(__file__).parent / "frontend"

    # Check if node_modules exists, if not install dependencies
    node_modules_path = frontend_dir / "node_modules"
    if not node_modules_path.exists():
        print("Installing frontend dependencies...")
        result = subprocess.run(["npm", "install"], cwd=frontend_dir, shell=True)
        if result.returncode != 0:
            print("Failed to install frontend dependencies")
            return

    # Set environment variables for frontend
    env = os.environ.copy()
    env['NEXT_PUBLIC_BACKEND_URL'] = 'http://localhost:8000'

    # Run the frontend development server
    frontend_process = subprocess.Popen(
        ["npm", "run", "dev"],
        cwd=frontend_dir,
        env=env,
        shell=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True
    )

    # Monitor the process
    while True:
        output = frontend_process.stdout.readline()
        if output == '' and frontend_process.poll() is not None:
            break
        if output:
            print(output.strip())

    rc = frontend_process.poll()
    return rc

def main():
    """Main function to start both backend and frontend."""
    print("Starting Todo App setup and run...")

    # Run backend in a separate thread
    backend_thread = threading.Thread(target=run_backend)
    backend_thread.daemon = True
    backend_thread.start()

    # Give backend a moment to start
    time.sleep(2)

    # Run frontend
    try:
        run_frontend()
    except KeyboardInterrupt:
        print("\nShutting down servers...")
        sys.exit(0)

if __name__ == "__main__":
    main()