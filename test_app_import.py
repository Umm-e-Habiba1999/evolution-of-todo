import sys
import os

print(f"Running Python: {sys.executable}")
print(f"Python path: {sys.path[:3]}...")  # Show first 3 entries

# Add the src directory to the Python path so that 'from phase2...' imports work
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from phase2.main import app
    print("SUCCESS: Main app imported successfully!")
    print(f"App title: {app.title}")
    print(f"App routes: {[route.path for route in app.routes]}")
except ImportError as e:
    print(f"FAILED: Could not import main app: {e}")
    import traceback
    traceback.print_exc()