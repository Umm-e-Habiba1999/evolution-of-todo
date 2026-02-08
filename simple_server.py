#!/usr/bin/env python3
"""Simple startup script for the Todo API server."""
import sys
import os
from pathlib import Path

def main():
    """Main entry point for the server."""
    # Add the src directory to the Python path
    src_dir = Path(__file__).parent / "src"
    sys.path.insert(0, str(src_dir))

    # Import the app
    from phase2.main import app

    import uvicorn

    print("Starting development server...")
    print("Starting server with command: uvicorn src.phase2.main:app --host 127.0.0.1 --port 8000")

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,  # Use standard port
        reload=False,  # Disable reload for now
        log_level="info"
    )

if __name__ == "__main__":
    main()