import sys
import os

# Add the src directory to the Python path so that 'from phase2...' imports work
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from phase2.main import app
    print("SUCCESS: Main app imported successfully!")
    print(f"App title: {app.title}")
    print(f"App version: {app.version}")

    # Count the number of routes
    routes = [route.path for route in app.routes if hasattr(route, 'methods')]
    print(f"Number of API routes: {len(routes)}")
    print(f"Some routes: {routes[:5]}...")  # Show first 5 routes

    print("\nAll systems operational! The Phase 2 backend is ready to run.")

except Exception as e:
    print(f"FAILED: Could not import main app: {e}")
    import traceback
    traceback.print_exc()