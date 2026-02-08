#!/usr/bin/env python3
"""Simple script to check if the server is running and accessible."""

import time
import requests
import socket
import subprocess
import sys
from pathlib import Path

def is_port_open(host, port):
    """Check if a port is open on the given host."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(2)  # 2 second timeout
        result = sock.connect_ex((host, port))
        return result == 0

def test_server_accessibility():
    """Test if the server is accessible via HTTP."""
    urls_to_test = [
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "http://0.0.0.0:8000"
    ]

    successful_tests = []

    for url in urls_to_test:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code in [200, 404, 405]:  # Expected responses
                successful_tests.append((url, response.status_code))
                print(f"[SUCCESS] {url} - Status: {response.status_code}")
            else:
                print(f"[UNEXPECTED] {url} - Status: {response.status_code}")
        except requests.exceptions.ConnectionError:
            print(f"[FAILED] {url} - Connection refused")
        except requests.exceptions.Timeout:
            print(f"[TIMEOUT] {url} - Request timed out")
        except Exception as e:
            print(f"[ERROR] {url} - {str(e)}")

    # Test API documentation specifically
    print("\n[TESTING] API Documentation:")
    try:
        docs_response = requests.get("http://localhost:8000/docs", timeout=5)
        if docs_response.status_code == 200:
            print(f"[SUCCESS] API Documentation accessible - Status: {docs_response.status_code}")
            return True
        else:
            print(f"[UNEXPECTED] API Documentation - Status: {docs_response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("[FAILED] API Documentation - Connection refused")
        return False
    except Exception as e:
        print(f"[ERROR] API Documentation - {str(e)}")
        return False

def main():
    print("[INFO] Checking if the Todo API server is running and accessible...")

    port = 8000

    # Check if port is open
    print(f"\n[CHECKING] Port {port} accessibility:")
    if is_port_open("localhost", port):
        print(f"[SUCCESS] Port {port} is open on localhost")
    else:
        print(f"[FAILED] Port {port} is not accessible on localhost")
        return False

    # Wait a moment for server to be fully ready
    print("\n[WAITING] Giving server a moment to be fully ready...")
    time.sleep(2)

    # Test server accessibility
    print("\n[TESTING] Server accessibility:")
    success = test_server_accessibility()

    if success:
        print("\n" + "="*60)
        print("[SUCCESS] Todo API server is running and accessible!")
        print("[INFO] You can access the API at http://localhost:8000")
        print("[INFO] API Documentation available at http://localhost:8000/docs")
        print("="*60)
        return True
    else:
        print("\n[ERROR] Server is not responding as expected")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)