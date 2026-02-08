#!/usr/bin/env python3
"""Development startup script for the Todo API server."""

import sys
import os
from pathlib import Path

def main():
    """Main entry point for the development server."""
    # Add the src directory to the Python path so that 'from phase2...' imports work
    src_dir = Path(__file__).parent / "src"
    sys.path.insert(0, str(src_dir))

    # Import the app
    from phase2.main import app

    import uvicorn

    print("Starting development server...")
    print("Starting server with command: uvicorn src.phase2.main:app --host 0.0.0.0 --port 8000 --reload")

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        reload=True,  # Enable auto-reload for development
        log_level="info"
    )

if __name__ == "__main__":
    main()