print("Testing import...")
try:
    from models.auth import RegisterRequest
    print("SUCCESS: Models imported")
except Exception as e:
    print(f"ERROR importing models: {e}")

try:
    from routes.auth import router
    print("SUCCESS: Routes imported")
except Exception as e:
    print(f"ERROR importing routes: {e}")

try:
    from main import app
    print("SUCCESS: Main app imported")
except Exception as e:
    print(f"ERROR importing main: {e}")

print("Test completed.")