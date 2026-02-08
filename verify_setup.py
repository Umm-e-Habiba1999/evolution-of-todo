#!/usr/bin/env python3
"""
Script to verify that the Todo App backend and frontend are running correctly.
"""

import requests
import sys
import subprocess
import time

def test_backend():
    """Test if the backend API is responding."""
    try:
        # Test the backend API
        response = requests.get("http://127.0.0.1:8080/docs", timeout=10)
        if response.status_code == 200:
            print("✅ Backend API server is running and responding (port 8080)")
            return True
        else:
            print(f"❌ Backend API server responded with status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Could not connect to backend API server: {e}")
        return False

def test_frontend():
    """Test if the frontend is running."""
    try:
        # Test the frontend
        response = requests.get("http://localhost:3003", timeout=15)
        if response.status_code == 200:
            print("✅ Frontend server is running and responding (port 3003)")
            return True
        elif response.status_code == 404:
            # Even if the main page is not found, the server might be running
            print("⚠️  Frontend server is running but main page not found (port 3003)")
            return True
        else:
            print(f"❌ Frontend server responded with unexpected status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Could not connect to frontend server: {e}")
        return False

def main():
    print("Verifying Todo App setup...")
    print("="*50)

    backend_ok = test_backend()
    print()
    frontend_ok = test_frontend()

    print()
    print("="*50)
    if backend_ok and frontend_ok:
        print("🎉 Todo App setup is complete and both servers are running!")
        print("\nAccess the applications:")
        print("- Frontend: http://localhost:3003")
        print("- API Docs: http://127.0.0.1:8080/docs")
        print("- ReDoc: http://127.0.0.1:8080/redoc")
        return 0
    else:
        print("❌ Some components are not running properly.")
        return 1

if __name__ == "__main__":
    sys.exit(main())