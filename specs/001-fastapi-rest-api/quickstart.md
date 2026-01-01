# Quickstart: Phase II - FastAPI REST API

**Date**: 2026-01-01
**Feature**: 001-fastapi-rest-api

## Overview

This guide provides step-by-step instructions for setting up, running, and testing the Phase II FastAPI REST API for the todo application.

## Prerequisites

Before starting, ensure you have:

- **Python 3.13+**: Download from https://www.python.org/downloads/
- **UV Package Manager**: Install from https://github.com/astral-sh/uv
- **Git**: For version control (optional but recommended)

### Verify Prerequisites

```bash
# Check Python version
python --version  # Should be 3.13 or higher

# Check UV installation
uv --version  # Should display version number
```

## Project Setup

### 1. Clone Repository (if not already)

```bash
git clone <repository-url>
cd evolution-of-todo
```

### 2. Verify Branch

```bash
# Check current branch (should be 001-fastapi-rest-api)
git branch

# If not on correct branch, checkout
git checkout 001-fastapi-rest-api
```

### 3. Create Directory Structure

```bash
# Create Phase II directory structure
mkdir -p src/phase2/models
mkdir -p src/phase2/services
mkdir -p src/phase2/repository
mkdir -p src/phase2/api
mkdir -p src/phase2/utils
mkdir -p tests/contract
mkdir -p tests/integration
mkdir -p tests/unit
```

### 4. Initialize UV Project

```bash
# Initialize UV project in repository root
uv init
```

This creates a `pyproject.toml` file.

### 5. Add Dependencies

```bash
# Add core dependencies
uv add fastapi uvicorn[standard] pydantic

# Add development dependencies (optional, for testing)
uv add --dev pytest pytest-asyncio httpx
```

**Note**: This creates `uv.lock` file for reproducible builds.

## Running the API

### Start Development Server

```bash
# Run API server with auto-reload
uv run uvicorn src.phase2.main:app --reload
```

**Output**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using StatReload
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Start on Custom Port

```bash
# Run on port 9000 instead of default 8000
uv run uvicorn src.phase2.main:app --port 9000 --reload
```

### Start on Specific Host

```bash
# Run on localhost only (not accessible from network)
uv run uvicorn src.phase2.main:app --host 127.0.0.1 --port 8000 --reload
```

## Accessing the API

Once the server is running, you can access:

### API Endpoints

- **Base URL**: http://localhost:8000
- **Todos Endpoint**: http://localhost:8000/api/todos

### Interactive Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

Open http://localhost:8000/docs in your browser to see interactive documentation with:
- List of all endpoints
- Request/response schemas
- Try-it-out functionality
- Example requests

## Testing the API

### Using cURL

#### 1. Create a Todo

```bash
curl -X POST http://localhost:8000/api/todos \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Buy groceries",
    "description": "Get milk, eggs, and bread"
  }'
```

**Expected Response** (201 Created):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Get milk, eggs, and bread",
  "status": "incomplete"
}
```

#### 2. List All Todos

```bash
curl http://localhost:8000/api/todos
```

**Expected Response** (200 OK):
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Get milk, eggs, and bread",
    "status": "incomplete"
  }
]
```

#### 3. Get Single Todo

```bash
curl http://localhost:8000/api/todos/1
```

**Expected Response** (200 OK):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Get milk, eggs, and bread",
  "status": "incomplete"
}
```

#### 4. Update Todo (Partial - PATCH)

```bash
curl -X PATCH http://localhost:8000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "complete"}'
```

**Expected Response** (200 OK):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Get milk, eggs, and bread",
  "status": "complete"
}
```

#### 5. Replace Todo (Full - PUT)

```bash
curl -X PUT http://localhost:8000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Buy groceries and supplies",
    "description": "Get milk, eggs, bread, and paper towels",
    "status": "incomplete"
  }'
```

**Expected Response** (200 OK):
```json
{
  "id": 1,
  "title": "Buy groceries and supplies",
  "description": "Get milk, eggs, bread, and paper towels",
  "status": "incomplete"
}
```

#### 6. Delete Todo

```bash
curl -X DELETE http://localhost:8000/api/todos/1
```

**Expected Response** (204 No Content): Empty response body

### Using Python Requests Library

```python
import requests

BASE_URL = "http://localhost:8000"

# Create a todo
response = requests.post(f"{BASE_URL}/api/todos", json={
    "title": "Buy groceries",
    "description": "Get milk and eggs"
})
print(response.status_code)  # 201
print(response.json())

# List all todos
response = requests.get(f"{BASE_URL}/api/todos")
print(response.json())

# Get single todo
response = requests.get(f"{BASE_URL}/api/todos/1")
print(response.json())

# Update todo
response = requests.patch(f"{BASE_URL}/api/todos/1", json={
    "status": "complete"
})
print(response.json())

# Delete todo
response = requests.delete(f"{BASE_URL}/api/todos/1")
print(response.status_code)  # 204
```

### Using Interactive Documentation (Easiest)

1. Open http://localhost:8000/docs in your browser
2. Click on an endpoint (e.g., "POST /api/todos")
3. Click "Try it out"
4. Fill in the request body
5. Click "Execute"
6. See the response below

## Error Scenarios

### Validation Errors

```bash
# Missing required field
curl -X POST http://localhost:8000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries"}'  # Missing description
```

**Response** (422 Unprocessable Entity):
```json
{
  "detail": [
    {
      "loc": ["body", "description"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

### Not Found Errors

```bash
# Non-existent todo ID
curl http://localhost:8000/api/todos/999
```

**Response** (404 Not Found):
```json
{
  "detail": "Todo with ID 999 not found"
}
```

### Invalid ID Format

```bash
# Invalid ID (non-numeric)
curl http://localhost:8000/api/todos/abc
```

**Response** (422 Unprocessable Entity):
```json
{
  "detail": [
    {
      "loc": ["path", "todo_id"],
      "msg": "value is not a valid integer",
      "type": "int_parsing"
    }
  ]
}
```

## Running Tests (Optional)

If you added testing dependencies:

### Run All Tests

```bash
# Run pytest
uv run pytest

# Run with verbose output
uv run pytest -v

# Run with coverage
uv run pytest --cov=src.phase2 --cov-report=html
```

### Run Specific Tests

```bash
# Run unit tests only
uv run pytest tests/unit

# Run integration tests only
uv run pytest tests/integration

# Run contract tests only
uv run pytest tests/contract
```

## Common Issues and Solutions

### Port Already in Use

**Error**: `Address already in use`

**Solution**: Use different port
```bash
uv run uvicorn src.phase2.main:app --port 9000 --reload
```

### Module Not Found Errors

**Error**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**: Install dependencies
```bash
uv add fastapi uvicorn[standard] pydantic
```

### Import Errors

**Error**: `ImportError: cannot import name 'TodoCreate'`

**Solution**: Ensure all files are created:
```bash
ls src/phase2/models/
ls src/phase2/services/
ls src/phase2/repository/
ls src/phase2/api/
```

### CORS Errors in Browser

**Error**: Browser shows CORS error when accessing API

**Solution**: Ensure CORS middleware is configured in `src/phase2/main.py`

## Stopping the Server

Press `CTRL+C` in the terminal where the server is running.

**Note**: Stopping the server clears all in-memory todos (no persistence).

## Development Workflow

### Typical Development Cycle

1. Make code changes
2. Server auto-reloads (if running with --reload flag)
3. Test changes using:
   - Interactive documentation: http://localhost:8000/docs
   - cURL commands
   - Python requests
4. Verify acceptance criteria
5. Repeat

### Hot Reload

The `--reload` flag enables automatic server restart when code changes:
```bash
uv run uvicorn src.phase2.main:app --reload
```

Changes to Python files are detected and server restarts automatically.

## Production Considerations

For production deployment (beyond Phase II scope):

1. **Remove `--reload` flag**:
   ```bash
   uv run uvicorn src.phase2.main:app --host 0.0.0.0 --port 8000
   ```

2. **Use process manager** (e.g., Supervisor, systemd)

3. **Add HTTPS/TLS** (when required)

4. **Add authentication/authorization** (Phase III+)

5. **Configure production CORS** (restrict origins)

Note: These are not part of Phase II scope.

## Next Steps

After successful setup:

1. Review interactive documentation at http://localhost:8000/docs
2. Test all CRUD operations
3. Verify error handling (404, 422 responses)
4. Verify CORS headers are present
5. Check OpenAPI JSON at http://localhost:8000/openapi.json
6. Run acceptance tests against specification

## Additional Resources

- **FastAPI Documentation**: https://fastapi.tiangolo.com/
- **Uvicorn Documentation**: https://www.uvicorn.org/
- **Pydantic Documentation**: https://docs.pydantic.dev/
- **UV Documentation**: https://github.com/astral-sh/uv
- **REST API Best Practices**: https://restfulapi.net/

## Support

For issues or questions:
1. Check error messages carefully
2. Review phase specification: `specs/001-fastapi-rest-api/spec.md`
3. Review implementation plan: `specs/001-fastapi-rest-api/plan.md`
4. Check logs in terminal for stack traces
