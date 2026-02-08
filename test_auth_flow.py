#!/usr/bin/env python3
"""
Test script to verify authentication flow works properly.
"""
import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_register():
    print("Testing registration...")
    register_url = f"{BASE_URL}/api/auth/register"

    # Test registration with valid data
    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123"
    }

    try:
        response = requests.post(register_url, json=user_data)
        print(f"Registration status: {response.status_code}")
        print(f"Registration response: {response.text}")

        if response.status_code == 201:
            print("[SUCCESS] Registration successful!")
            return True
        elif response.status_code == 409:
            print("[INFO] User already exists, continuing with login test...")
            return True
        else:
            print(f"[ERROR] Registration failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Registration error: {e}")
        return False

def test_login():
    print("\nTesting login...")
    login_url = f"{BASE_URL}/api/auth/login"

    # Test login with valid credentials
    login_data = {
        "username_or_email": "testuser",
        "password": "password123"
    }

    try:
        response = requests.post(login_url, json=login_data)
        print(f"Login status: {response.status_code}")
        print(f"Login response: {response.text}")

        if response.status_code == 200:
            data = response.json()
            if "access_token" in data and "refresh_token" in data:
                print("[SUCCESS] Login successful with tokens received!")
                return data["access_token"], data["refresh_token"]
            else:
                print("[ERROR] Login response doesn't contain tokens")
                return None, None
        else:
            print(f"[ERROR] Login failed with status {response.status_code}")
            return None, None
    except Exception as e:
        print(f"[ERROR] Login error: {e}")
        return None, None

def test_protected_endpoint(access_token):
    print("\nTesting protected endpoint...")
    tasks_url = f"{BASE_URL}/api/tasks"

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.get(tasks_url, headers=headers)
        print(f"Tasks endpoint status: {response.status_code}")

        if response.status_code in [200, 404]:  # 404 is OK if no tasks exist
            print("[SUCCESS] Protected endpoint accessible with token!")
            return True
        else:
            print(f"[ERROR] Protected endpoint failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Protected endpoint error: {e}")
        return False

def test_error_handling():
    print("\nTesting error handling...")

    # Test registration with existing user
    register_url = f"{BASE_URL}/api/auth/register"
    user_data = {
        "username": "testuser",  # Same user as before
        "email": "different@example.com",
        "password": "password123"
    }

    try:
        response = requests.post(register_url, json=user_data)
        print(f"Duplicate registration status: {response.status_code}")
        print(f"Duplicate registration response: {response.text}")

        if response.status_code == 409:
            print("[SUCCESS] Proper error handling for duplicate registration!")
        else:
            print("[ERROR] Expected 409 conflict for duplicate registration")
    except Exception as e:
        print(f"[ERROR] Error testing duplicate registration: {e}")

    # Test login with wrong password
    login_url = f"{BASE_URL}/api/auth/login"
    login_data = {
        "username_or_email": "testuser",
        "password": "wrongpassword"
    }

    try:
        response = requests.post(login_url, json=login_data)
        print(f"Wrong password login status: {response.status_code}")
        print(f"Wrong password response: {response.text}")

        if response.status_code == 401:
            print("[SUCCESS] Proper error handling for wrong password!")
        else:
            print("[ERROR] Expected 401 for wrong password")
    except Exception as e:
        print(f"[ERROR] Error testing wrong password: {e}")

if __name__ == "__main__":
    print("Starting authentication flow test...\n")

    # Test registration
    registration_success = test_register()

    # Test login
    access_token, refresh_token = test_login()

    # Test protected endpoint if we got tokens
    if access_token:
        test_protected_endpoint(access_token)

    # Test error handling
    test_error_handling()

    print("\nAuthentication flow test completed!")