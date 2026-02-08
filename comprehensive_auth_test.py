#!/usr/bin/env python3
"""
Comprehensive test of the authentication flow to ensure all issues are fixed.
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_registration():
    print("Testing registration...")

    # Test valid registration
    register_url = f"{BASE_URL}/api/auth/register"
    user_data = {
        "username": "testuser_comp",
        "email": "testcomp@example.com",
        "password": "password123"
    }

    response = requests.post(register_url, json=user_data)
    print(f"Registration status: {response.status_code}")
    print(f"Registration response: {response.text}")

    if response.status_code == 201:
        print("[SUCCESS] Valid registration successful!")
        return True
    else:
        print(f"[ERROR] Valid registration failed with status {response.status_code}")
        return False

def test_duplicate_registration():
    print("\nTesting duplicate registration error handling...")

    register_url = f"{BASE_URL}/api/auth/register"
    user_data = {
        "username": "testuser_comp",  # Same username as before
        "email": "different_email@example.com",
        "password": "password123"
    }

    response = requests.post(register_url, json=user_data)
    print(f"Duplicate registration status: {response.status_code}")
    print(f"Duplicate registration response: {response.text}")

    if response.status_code == 409:
        response_data = response.json()
        if "detail" in response_data and "already registered" in response_data["detail"]:
            print("[SUCCESS] Proper 409 error for duplicate registration with meaningful message!")
            return True
        else:
            print("[ERROR] Duplicate registration response doesn't have expected detail message")
            return False
    else:
        print(f"[ERROR] Expected 409 for duplicate registration, got {response.status_code}")
        return False

def test_validation_errors():
    print("\nTesting validation error handling...")

    register_url = f"{BASE_URL}/api/auth/register"
    invalid_user_data = {
        "username": "te",  # Too short
        "email": "invalid-email",  # Invalid email
        "password": "123"  # Too short
    }

    response = requests.post(register_url, json=invalid_user_data)
    print(f"Validation error status: {response.status_code}")
    print(f"Validation error response: {response.text}")

    if response.status_code == 422:
        response_data = response.json()
        if "detail" in response_data and isinstance(response_data["detail"], list):
            print("[SUCCESS] Proper 422 validation error with detailed field information!")
            return True
        else:
            print("[ERROR] Validation error response doesn't have expected detail array")
            return False
    else:
        print(f"[ERROR] Expected 422 for validation error, got {response.status_code}")
        return False

def test_login():
    print("\nTesting login...")

    login_url = f"{BASE_URL}/api/auth/login"
    login_data = {
        "username_or_email": "testuser_comp",
        "password": "password123"
    }

    response = requests.post(login_url, json=login_data)
    print(f"Login status: {response.status_code}")
    print(f"Login response keys: {list(response.json().keys()) if response.status_code == 200 else 'N/A'}")

    if response.status_code == 200:
        data = response.json()
        if "access_token" in data and "refresh_token" in data and "token_type" in data:
            print("[SUCCESS] Login successful with proper token response!")
            return data["access_token"], data["refresh_token"]
        else:
            print("[ERROR] Login response missing expected token fields")
            return None, None
    else:
        print(f"[ERROR] Login failed with status {response.status_code}")
        print(f"Login response: {response.text}")
        return None, None

def test_wrong_credentials():
    print("\nTesting wrong credentials error handling...")

    login_url = f"{BASE_URL}/api/auth/login"
    login_data = {
        "username_or_email": "testuser_comp",
        "password": "wrongpassword"
    }

    response = requests.post(login_url, json=login_data)
    print(f"Wrong credentials status: {response.status_code}")
    print(f"Wrong credentials response: {response.text}")

    if response.status_code == 401:
        response_data = response.json()
        if "detail" in response_data:
            print("[SUCCESS] Proper 401 error for wrong credentials with meaningful message!")
            return True
        else:
            print("[ERROR] Wrong credentials response doesn't have expected detail message")
            return False
    else:
        print(f"[ERROR] Expected 401 for wrong credentials, got {response.status_code}")
        return False

def test_protected_endpoint(access_token):
    print("\nTesting protected endpoint access...")

    if not access_token:
        print("✗ Cannot test protected endpoint without access token")
        return False

    tasks_url = f"{BASE_URL}/api/tasks"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    response = requests.get(tasks_url, headers=headers)
    print(f"Protected endpoint status: {response.status_code}")

    # 200 (success) or 404 (no tasks) are both acceptable for successful authentication
    if response.status_code in [200, 404, 405]:  # 405 if it's a POST-only endpoint
        print("[SUCCESS] Protected endpoint accessible with valid token!")
        return True
    else:
        print(f"[ERROR] Protected endpoint failed with status {response.status_code}")
        return False

def main():
    print("Starting comprehensive authentication tests...\n")

    # Test registration
    reg_success = test_registration()

    # Test duplicate registration error handling
    dup_success = test_duplicate_registration()

    # Test validation error handling
    val_success = test_validation_errors()

    # Test login
    access_token, refresh_token = test_login()
    login_success = access_token is not None

    # Test wrong credentials error handling
    wrong_cred_success = test_wrong_credentials()

    # Test protected endpoint
    protected_success = test_protected_endpoint(access_token)

    print(f"\nTest Results:")
    print(f"- Registration: {'PASS' if reg_success else 'FAIL'}")
    print(f"- Duplicate Registration Error: {'PASS' if dup_success else 'FAIL'}")
    print(f"- Validation Error: {'PASS' if val_success else 'FAIL'}")
    print(f"- Login: {'PASS' if login_success else 'FAIL'}")
    print(f"- Wrong Credentials Error: {'PASS' if wrong_cred_success else 'FAIL'}")
    print(f"- Protected Endpoint: {'PASS' if protected_success else 'FAIL'}")

    all_passed = all([
        reg_success, dup_success, val_success,
        login_success, wrong_cred_success, protected_success
    ])

    print(f"\nOverall Result: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")
    return all_passed

if __name__ == "__main__":
    main()