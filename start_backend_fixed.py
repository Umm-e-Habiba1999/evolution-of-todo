#!/usr/bin/env python3
"""Fixed startup script for the Todo API server that ensures proper accessibility."""

import sys
import os
import time
import threading
import webbrowser
import subprocess
from pathlib import Path
import socket

def is_port_available(port, host='localhost'):
    """Check if a port is available."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind((host, port))
            return True
        except OSError:
            return False

def is_port_in_use(port, host='localhost'):
    """Check if a port is in use."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1)
        try:
            s.connect((host, port))
            return True
        except OSError:
            return False

def wait_for_server(host='localhost', port=8000, timeout=30):
    """Wait for the server to become available."""
    print(f"[INFO] Waiting for server to start on {host}:{port}...")

    for i in range(timeout):
        if is_port_in_use(port, host):
            print(f"[SUCCESS] Server is listening on {host}:{port}")

            # Test basic connectivity
            try:
                import requests
                response = requests.get(f"http://{host}:{port}/docs", timeout=5)
                if response.status_code == 200:
                    print(f"[SUCCESS] Server responded with status {response.status_code}")
                    return True
            except ImportError:
                # If requests is not available, just check port
                return True
            except Exception:
                pass  # Continue waiting

        print(".", end="", flush=True)
        time.sleep(1)

    print(f"\n[ERROR] Server did not start within {timeout} seconds")
    return False

def main():
    """Main entry point for the application."""
    print("[INFO] Starting Todo API server with proper configuration...")

    # Add the src directory to the Python path
    src_dir = Path(__file__).parent / "src"
    sys.path.insert(0, str(src_dir))

    # Check if port 8000 is available
    if not is_port_available(8000):
        print("[WARNING] Port 8000 is already in use. Please stop any existing server first.")
        return

    print("[INFO] Configuring server with proper import string for uvicorn...")

    # Use subprocess to run uvicorn with the import string to avoid relative import issues
    import uvicorn
    import argparse

    parser = argparse.ArgumentParser(description='Start the Todo API server')
    parser.add_argument('--host', default='127.0.0.1', help='Host to bind to (default: 127.0.0.1)')
    parser.add_argument('--port', type=int, default=8000, help='Port to bind to (default: 8000)')
    parser.add_argument('--reload', action='store_true', help='Enable auto-reload (development)')

    args = parser.parse_args()

    print(f"[INFO] Starting Todo API server on {args.host}:{args.port}")
    print("[INFO] Press Ctrl+C to stop the server")

    # Use import string to avoid relative import issues with uvicorn reload
    uvicorn.run(
        "src.phase2.main:app",
        host=args.host,
        port=args.port,
        reload=args.reload,
        log_level="info"
    )

if __name__ == "__main__":
    main()