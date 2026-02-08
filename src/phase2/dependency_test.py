try:
    import fastapi
    print('SUCCESS: FastAPI imported')
except ImportError as e:
    print(f'ERROR: FastAPI import failed - {e}')

try:
    from sqlmodel import SQLModel
    print('SUCCESS: SQLModel imported')
except ImportError as e:
    print(f'ERROR: SQLModel import failed - {e}')

try:
    from jose import jwt
    print('SUCCESS: python-jose imported')
except ImportError as e:
    print(f'ERROR: python-jose import failed - {e}')

try:
    from passlib.context import CryptContext
    print('SUCCESS: passlib imported')
except ImportError as e:
    print(f'ERROR: passlib import failed - {e}')

try:
    import uvicorn
    print('SUCCESS: uvicorn imported')
except ImportError as e:
    print(f'ERROR: uvicorn import failed - {e}')

# Test main app import
try:
    from main import app
    print(f'SUCCESS: Main app imported, has {len(app.routes)} routes')
except Exception as e:
    print(f'ERROR: Main app import failed - {e}')
    import traceback
    traceback.print_exc()