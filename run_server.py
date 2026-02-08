#!/usr/bin/env python3
"""Production-ready startup script for the Todo API server."""

import sys
import os
from pathlib import Path

def main():
    """Main entry point for the application."""
    import uvicorn
    import argparse

    parser = argparse.ArgumentParser(description='Start the Todo API server')
    parser.add_argument('--host', default='127.0.0.1', help='Host to bind to (default: 127.0.0.1)')
    parser.add_argument('--port', type=int, default=8000, help='Port to bind to (default: 8000)')
    parser.add_argument('--reload', action='store_true', help='Enable auto-reload (development)')

    args = parser.parse_args()

    print(f"Starting Todo API server on {args.host}:{args.port}")
    print("Press Ctrl+C to stop the server")

    if args.reload:
        # When using reload, uvicorn needs the import string instead of the app object
        uvicorn.run(
            "src.phase2.main:app",
            host=args.host,
            port=args.port,
            reload=True,
            log_level="info"
        )
    else:
        # For production, we still use the import string to avoid relative import issues
        uvicorn.run(
            "src.phase2.main:app",
            host=args.host,
            port=args.port,
            log_level="info"
        )

if __name__ == "__main__":
    main()