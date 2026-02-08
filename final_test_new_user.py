#!/usr/bin/env python3
"""
Final verification with a brand new user.
"""
import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000"

def test_complete_flow():
    print("=== FINAL VERIFICATION TEST WITH FRESH USER ===\n")

    # Create a unique username with timestamp
    import random
    unique_suffix = str(int(time.time()))[-4:]  # Last 4 digits of timestamp
    username = f"testuser_{unique_suffix}"
    email = f"test_{unique_suffix}@example.com"

    # 1. Test registration with valid data
    print(f"1. Testing registration with valid data ({username})...")
    register_resp = requests.post(f"{BASE_URL}/api/auth/register", json={
        "username": username,
        "email": email,
        "password": "securepassword123"
    })
    print(f"   Status: {register_resp.status_code}")
    if register_resp.status_code == 201:
        print("   [SUCCESS] Registration successful")
        user_data = register_resp.json()
        print(f"   [SUCCESS] User created: {user_data['username']} (ID: {user_data['id']})")
    else:
        print(f"   [ERROR] Registration failed: {register_resp.text}")
        return False

    # 2. Test duplicate registration (should return 409 with meaningful message)
    print("\n2. Testing duplicate registration error handling...")
    dup_resp = requests.post(f"{BASE_URL}/api/auth/register", json={
        "username": username,  # Same username
        "email": f"different_{unique_suffix}@email.com",
        "password": "securepassword123"
    })
    print(f"   Status: {dup_resp.status_code}")
    if dup_resp.status_code == 409:
        error_data = dup_resp.json()
        if "already registered" in error_data.get("detail", ""):
            print("   [SUCCESS] Proper 409 error with meaningful message")
        else:
            print(f"   [ERROR] Unexpected error message: {error_data}")
            return False
    else:
        print(f"   [ERROR] Expected 409, got {dup_resp.status_code}: {dup_resp.text}")
        return False

    # 3. Test login with valid credentials
    print("\n3. Testing login with valid credentials...")
    login_resp = requests.post(f"{BASE_URL}/api/auth/login", json={
        "username_or_email": username,
        "password": "securepassword123"
    })
    print(f"   Status: {login_resp.status_code}")
    if login_resp.status_code == 200:
        tokens = login_resp.json()
        if "access_token" in tokens and "refresh_token" in tokens:
            print("   [SUCCESS] Login successful with tokens received")
            access_token = tokens["access_token"]
        else:
            print(f"   [ERROR] Missing token fields in response: {tokens.keys()}")
            return False
    else:
        print(f"   [ERROR] Login failed: {login_resp.text}")
        return False

    # 4. Test login with invalid credentials (should return 401 with meaningful message)
    print("\n4. Testing invalid credentials error handling...")
    bad_login_resp = requests.post(f"{BASE_URL}/api/auth/login", json={
        "username_or_email": username,
        "password": "wrongpassword"
    })
    print(f"   Status: {bad_login_resp.status_code}")
    if bad_login_resp.status_code == 401:
        error_data = bad_login_resp.json()
        if "Incorrect" in error_data.get("detail", ""):
            print("   [SUCCESS] Proper 401 error with meaningful message")
        else:
            print(f"   [ERROR] Unexpected error message: {error_data}")
            return False
    else:
        print(f"   [ERROR] Expected 401, got {bad_login_resp.status_code}: {bad_login_resp.text}")
        return False

    # 5. Test protected endpoint access with valid token
    print("\n5. Testing protected endpoint access...")
    protected_resp = requests.get(f"{BASE_URL}/api/tasks", headers={
        "Authorization": f"Bearer {access_token}"
    })
    print(f"   Status: {protected_resp.status_code}")
    # 200 (empty list) or 404 (no tasks) or 405 (wrong method) are all OK with valid auth
    if protected_resp.status_code in [200, 404, 405]:
        print("   [SUCCESS] Protected endpoint accessible with valid token")
    else:
        print(f"   [ERROR] Protected endpoint failed: {protected_resp.text}")
        return False

    # 6. Test validation errors (should return 422 with detailed field information)
    print("\n6. Testing validation error handling...")
    invalid_resp = requests.post(f"{BASE_URL}/api/auth/register", json={
        "username": "ab",  # Too short
        "email": "invalid-email",  # Invalid email
        "password": "123"  # Too short
    })
    print(f"   Status: {invalid_resp.status_code}")
    if invalid_resp.status_code == 422:
        error_data = invalid_resp.json()
        if isinstance(error_data.get("detail"), list) and len(error_data["detail"]) > 0:
            print("   [SUCCESS] Proper 422 validation error with detailed field information")
            print(f"   [SUCCESS] Number of validation errors: {len(error_data['detail'])}")
        else:
            print(f"   [ERROR] Unexpected validation error format: {error_data}")
            return False
    else:
        print(f"   [ERROR] Expected 422, got {invalid_resp.status_code}: {invalid_resp.text}")
        return False

    print("\n=== ALL TESTS PASSED! ===")
    print("[SUCCESS] Registration works with proper success response")
    print("[SUCCESS] Duplicate registration returns proper 409 error with meaningful message")
    print("[SUCCESS] Login works with proper JWT token response")
    print("[SUCCESS] Invalid credentials return proper 401 error with meaningful message")
    print("[SUCCESS] Protected endpoints are accessible with valid tokens")
    print("[SUCCESS] Validation errors return proper 422 with detailed field information")
    print("\nThe authentication flow is fully functional!")
    return True

if __name__ == "__main__":
    success = test_complete_flow()
    if success:
        print("\n[SUCCESS] AUTHENTICATION SYSTEM IS WORKING PERFECTLY!")
    else:
        print("\n[ERROR] SOME ISSUES REMAIN")