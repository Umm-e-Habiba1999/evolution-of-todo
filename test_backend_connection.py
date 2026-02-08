# Simple Python script to verify the backend functionality
import requests
import json
import time

def test_api():
    print("🧪 Testing Todo App API endpoints...")

    base_url = "http://127.0.0.1:8000"

    # Test if server is running
    try:
        response = requests.get(f"{base_url}/docs", timeout=5)
        if response.status_code == 200:
            print("✅ Backend server is running")
        else:
            print(f"❌ Backend server returned status {response.status_code}")
            return
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend server. Make sure it's running on http://127.0.0.1:8000")
        return

    # Test auth endpoints exist
    try:
        # Test register endpoint (should return validation error with empty data, not 404)
        response = requests.post(f"{base_url}/api/auth/register", json={})
        if response.status_code in [422, 400]:  # Validation error is expected
            print("✅ Auth endpoints are accessible")
        else:
            print(f"❌ Auth endpoints not working as expected, got status {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing auth endpoints: {e}")

if __name__ == "__main__":
    test_api()