#!/usr/bin/env python3
"""Test script to check if the server is accessible."""

import requests
import socket
import time
import subprocess
import signal
import os

def test_port_availability(port):
    """Test if a port is available."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(('localhost', port))
            return True
        except OSError:
            return False

def check_server_running():
    """Check if there's a process running on port 8000."""
    import psutil

    for proc in psutil.process_iter(['pid', 'name']):
        try:
            connections = proc.net_connections(kind='inet')
            for conn in connections:
                if conn.laddr and conn.laddr.port == 8000:
                    return proc.pid, proc.name()
        except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError):
            continue
    return None, None

def main():
    print("[INFO] Checking server status...")

    # Check if port 8000 is available
    if not test_port_availability(8000):
        print("[SUCCESS] Port 8000 is in use (likely by our server)")

        # Check what process is using the port
        pid, name = check_server_running()
        if pid:
            print(f"   Process: {name} (PID: {pid})")
    else:
        print("[ERROR] Port 8000 is not in use")
        return

    print("\n[INFO] Testing server accessibility...")

    # Test different addresses
    test_urls = [
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "http://0.0.0.0:8000"
    ]

    for url in test_urls:
        try:
            response = requests.get(url, timeout=5)
            print(f"[SUCCESS] {url} - Status: {response.status_code}")
        except Exception as e:
            print(f"[ERROR] {url} - Error: {str(e)}")

    # Test API docs specifically
    try:
        docs_response = requests.get("http://localhost:8000/docs", timeout=5)
        print(f"\n[SUCCESS] API Documentation accessible - Status: {docs_response.status_code}")
    except Exception as e:
        print(f"\n[ERROR] API Documentation not accessible - Error: {str(e)}")

if __name__ == "__main__":
    main()