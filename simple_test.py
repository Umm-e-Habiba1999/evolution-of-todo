import sys
print("Python executable:", sys.executable)

try:
    import fastapi
    print("FastAPI imported successfully")
except ImportError as e:
    print(f"FastAPI import failed: {e}")

try:
    import sqlmodel
    print("SQLModel imported successfully")
except ImportError as e:
    print(f"SQLModel import failed: {e}")