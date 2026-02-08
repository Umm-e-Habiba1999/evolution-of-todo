try:
    import sqlmodel
    print(f"SQLModel imported successfully. Version: {sqlmodel.__version__}")
except ImportError as e:
    print(f"Failed to import sqlmodel: {e}")

try:
    import sys
    import os
    sys.path.insert(0, os.path.join(os.getcwd(), 'src'))
    from phase2.main import app
    print("Main app imported successfully!")
except ImportError as e:
    print(f"Failed to import main app: {e}")
    import traceback
    traceback.print_exc()