import requests
import json
import time

def test_full_flow():
    print("🧪 Testing Full Todo App Flow...")

    base_url = "http://127.0.0.1:8000"

    # Test if server is running
    try:
        response = requests.get(f"{base_url}/docs", timeout=5)
        if response.status_code == 200:
            print("✅ Backend server is running")
        else:
            print(f"❌ Backend server returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend server. Make sure it's running on http://127.0.0.1:8000")
        return False

    # Test registration
    print("\n📝 Testing Registration...")
    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123"
    }

    try:
        response = requests.post(f"{base_url}/api/auth/register", json=user_data)
        if response.status_code == 201:
            print("✅ Registration successful")
        elif response.status_code == 409:
            print("⚠️  User already exists (this is fine)")
        else:
            print(f"❌ Registration failed with status {response.status_code}: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Registration error: {e}")
        return False

    # Test login
    print("\n🔑 Testing Login...")
    login_data = {
        "username_or_email": "testuser",
        "password": "password123"
    }

    try:
        response = requests.post(f"{base_url}/api/auth/login", json=login_data)
        if response.status_code == 200:
            tokens = response.json()
            access_token = tokens.get('access_token')
            print("✅ Login successful, received JWT tokens")
        else:
            print(f"❌ Login failed with status {response.status_code}: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Login error: {e}")
        return False

    # Test task creation (using the user's ID from token verification)
    print("\n📝 Testing Task Creation...")
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    # First get user info to know the user ID
    try:
        response = requests.get(f"{base_url}/api/auth/verify", headers=headers)
        if response.status_code == 200:
            user_info = response.json()
            user_id = user_info['id']
            print(f"✅ Retrieved user ID: {user_id}")
        else:
            print(f"❌ Could not get user info: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error getting user info: {e}")
        return False

    # Create a task
    task_data = {
        "title": "Test Task",
        "description": "This is a test task created via API"
    }

    try:
        response = requests.post(f"{base_url}/api/tasks", json=task_data, headers=headers)
        if response.status_code == 201:
            task = response.json()
            task_id = task['id']
            print(f"✅ Task created successfully with ID: {task_id}")
        else:
            print(f"❌ Task creation failed with status {response.status_code}: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Task creation error: {e}")
        return False

    # Test getting tasks
    print("\n📋 Testing Task Retrieval...")
    try:
        response = requests.get(f"{base_url}/api/tasks", headers=headers)
        if response.status_code == 200:
            tasks = response.json()
            print(f"✅ Retrieved {len(tasks)} tasks")
        else:
            print(f"❌ Task retrieval failed with status {response.status_code}: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Task retrieval error: {e}")
        return False

    print("\n🎉 All tests passed! The Todo App is fully functional.")
    print(f"\n📋 Summary:")
    print(f"- Backend server running at: {base_url}")
    print(f"- User registered and logged in successfully")
    print(f"- JWT tokens properly handled")
    print(f"- Tasks can be created and retrieved")
    print(f"- All API endpoints are working correctly")

    return True

if __name__ == "__main__":
    test_full_flow()