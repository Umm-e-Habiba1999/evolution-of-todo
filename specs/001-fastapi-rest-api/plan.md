# Implementation Plan: Phase II - FastAPI REST API

**Branch**: `001-fastapi-rest-api` | **Date**: 2026-01-01 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-fastapi-rest-api/spec.md`

## Summary

Phase II delivers a FastAPI-based REST API providing HTTP endpoints for CRUD operations on todos while maintaining in-memory storage from Phase I. The architecture separates HTTP handling (FastAPI endpoints), business logic (services), data access (repository), and data models (Pydantic schemas). All Phase II code resides in a separate directory structure (`src/phase2/`) with no modifications to Phase I files. The API provides full CRUD capabilities, status management, proper HTTP status codes, validation, CORS support, and automatic OpenAPI documentation.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: FastAPI, Uvicorn, Pydantic, uv
**Storage**: In-memory Python data structures (no persistence)
**Testing**: pytest with FastAPI TestClient (optional per spec)
**Target Platform**: Cross-platform web server (Windows, macOS, Linux)
**Project Type**: REST API web service
**Performance Goals**: 200ms response time for in-memory operations; 1000 concurrent requests per second; server startup within 2 seconds
**Constraints**: No databases, no file I/O, no persistence beyond session, no authentication, no authorization, no pagination/filtering/sorting
**Scale/Scope**: Single user, single session, 10-100 todos expected, runs on configurable port (default: 8000)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-Driven Development (MANDATORY) | ✅ PASS | Following spec-first workflow |
| II. Agent Behavior Rules | ✅ PASS | No feature invention; implementation matches spec |
| III. Phase Governance | ✅ PASS | Strict Phase II scope; no future-phase features; preserves Phase I unchanged |
| IV. Technology Constraints | ✅ PASS | Python 3.13+, FastAPI, in-memory storage only, no databases/files |
| V. Quality Principles | ✅ PASS | Clean architecture with separation of concerns; RESTful API design |

**Result**: All gates PASS - proceeding with implementation planning.

## Project Structure

### Documentation (this feature)

```text
specs/001-fastapi-rest-api/
├── plan.md              # This file (/sp.plan command output)
├── spec.md              # Feature specification
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
│   └── openapi.json     # API contract specification
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/phase2/
├── main.py              # FastAPI application entry point
├── models/              # Data models and Pydantic schemas
│   ├── __init__.py
│   ├── todo.py          # Todo dataclass/domain model
│   └── schemas.py       # Request/response schemas (Pydantic)
├── services/            # Business logic layer
│   ├── __init__.py
│   └── todo_service.py  # Todo business operations
├── repository/          # Data access layer
│   ├── __init__.py
│   └── todo_repository.py # In-memory storage with CRUD operations
├── api/                 # FastAPI endpoints
│   ├── __init__.py
│   └── todos.py         # Todo API routes
└── utils/               # Shared utilities
    ├── __init__.py
    └── errors.py        # Custom exceptions and error handlers

tests/                   # Optional test directory (per spec)
├── contract/            # Contract tests (API integration tests)
├── integration/         # Integration tests
└── unit/                # Unit tests

pyproject.toml           # UV project configuration
README.md                # Phase II documentation (optional)
```

**Structure Decision**: Clean architecture with layered separation:
- `api/`: HTTP endpoints (FastAPI routers)
- `services/`: Business logic orchestration
- `repository/`: Data access and storage (in-memory)
- `models/`: Data models and validation schemas (Pydantic)
- `utils/`: Cross-cutting concerns (error handling)

This structure follows Quality Principles from constitution and enables independent testing of each layer.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No complexity violations detected. This implementation uses clean architecture with clear separation of concerns, suitable for Phase II scope.

## Architecture

### Component Diagram

```
┌─────────────────────────────────────────────┐
│              main.py                      │
│   (FastAPI app, CORS, documentation)      │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│              api/todos.py                 │
│   (HTTP endpoints: GET, POST, PUT, PATCH, DELETE) │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│         services/todo_service.py          │
│   (business logic, validation, orchestration)     │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│      repository/todo_repository.py       │
│   (in-memory CRUD operations, ID generation)       │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│           models/todo.py                 │
│   (Todo dataclass/domain model)          │
│   models/schemas.py (Pydantic schemas)   │
└─────────────────────────────────────────────┘
```

### Data Flow

1. Client sends HTTP request to FastAPI endpoint
2. `api/todos.py` validates request using Pydantic schemas
3. `services/todo_service.py` applies business logic
4. `repository/todo_repository.py` performs CRUD on in-memory data structure
5. Response formatted with appropriate HTTP status code and JSON body
6. CORS headers added automatically

## Technical Decisions

### 1. FastAPI Framework

**Decision**: FastAPI for REST API implementation

**Rationale**:
- Built-in Pydantic validation for request/response schemas
- Automatic OpenAPI documentation generation (satisfies FR-013)
- Async support for better performance
- Type hints provide excellent IDE support
- CORS middleware built-in (satisfies FR-012)
- Industry standard for modern Python APIs

**Alternatives Considered**:
- Flask: Would require additional setup for validation, documentation, and async
- Django REST Framework: Overkill for this scope; requires Django project structure
- Raw aiohttp: Too much boilerplate; no built-in validation or documentation

### 2. In-Memory Storage Strategy

**Decision**: Python list with sequential integer IDs for in-memory storage

**Rationale**:
- Simplest data structure for sequential ID assignment
- No external dependencies required
- Sufficient for Phase II scope (single user, session-scoped)
- Consistent with Phase I approach

**Implementation**: `tasks = []` list with `next_id = max([t.id for t in tasks], default=0) + 1`

**Alternatives Considered**:
- Dictionary: Would add complexity without benefit for sequential IDs
- Custom class with locking: Not needed for single-threaded API server

### 3. Request/Response Validation

**Decision**: Pydantic models for all request and response schemas

**Rationale**:
- Automatic validation and type coercion
- Clear contract definition in code
- Integrates seamlessly with FastAPI
- Generates OpenAPI documentation automatically
- Handles string length validation (title: 1-100 chars, description: 1-280 chars)

**Schema Structure**:
- `TodoCreate`: Request schema for creating todos (title, description)
- `TodoUpdate`: Request schema for updating todos (optional fields for PATCH)
- `TodoReplace`: Request schema for replacing todos (required fields for PUT)
- `TodoResponse`: Response schema for returning todos (id, title, description, status)

### 4. HTTP Status Code Strategy

**Decision**: Follow RESTful conventions with specific codes per operation:

| Operation | Success Code | Error Codes |
|-----------|--------------|-------------|
| Create | 201 Created | 422 Validation, 500 Server Error |
| Read All | 200 OK | 500 Server Error |
| Read One | 200 OK | 404 Not Found, 422 Validation, 500 Server Error |
| Update (PUT) | 200 OK | 404 Not Found, 422 Validation, 500 Server Error |
| Update (PATCH) | 200 OK | 404 Not Found, 422 Validation, 500 Server Error |
| Delete | 204 No Content | 404 Not Found, 422 Validation, 500 Server Error |

**Rationale**:
- HTTP 201 for creation: signals resource created with location
- HTTP 204 for deletion: indicates successful deletion with no content
- HTTP 404 for non-existent resources: clear client error
- HTTP 422 for validation errors: standard FastAPI validation failure code
- HTTP 500 for unexpected errors: server-side failure

### 5. Separate Phase II Directory Structure

**Decision**: All Phase II code under `src/phase2/` with no modifications to Phase I files

**Rationale**:
- Strict adherence to constitutional requirement to preserve Phase I unchanged
- Clear separation between phases
- Enables parallel usage of both Phase I (CLI) and Phase II (API)
- No risk of accidentally breaking Phase I functionality

**Alternatives Considered**:
- Modifying existing files in repository root: Violates constitution
- Putting Phase II code in subdirectory of existing files: Risk of affecting Phase I

### 6. CORS Configuration

**Decision**: Enable CORS with permissive settings for development

**Rationale**:
- Allows cross-origin requests from web browsers (satisfies FR-012)
- Essential for frontend development in future phases
- No security concerns for this phase (no authentication required)

**Configuration**:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 7. Package Management with UV

**Decision**: Use UV for dependency management and virtual environment

**Rationale**:
- Modern, fast Python package manager
- Lockfile support for reproducible builds
- Consistent with Phase I requirements (UV specified in prompt)
- Better performance than pip/venv

**Configuration**: `pyproject.toml` with dependencies and `[tool.uv]` section

### 8. Server Implementation

**Decision**: Uvicorn ASGI server with auto-reload for development

**Rationale**:
- Official ASGI server for FastAPI
- Supports async operations
- Auto-reload improves development experience
- Production-ready for Phase II scope

**Alternatives Considered**:
- Hypercorn: Alternative ASGI server, less commonly used with FastAPI
- Gunicorn with Uvicorn workers: Overkill for single-instance Phase II

### 9. API Endpoint Structure

**Decision**: RESTful resource-based structure

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/todos` | GET | List all todos |
| `/api/todos` | POST | Create a new todo |
| `/api/todos/{todo_id}` | GET | Get a single todo by ID |
| `/api/todos/{todo_id}` | PUT | Replace an entire todo |
| `/api/todos/{todo_id}` | PATCH | Partially update a todo |
| `/api/todos/{todo_id}` | DELETE | Delete a todo |

**Rationale**:
- Follows RESTful conventions
- Intuitive for API consumers
- Consistent with industry standards
- Aligns with FastAPI automatic OpenAPI generation

**Alternatives Considered**:
- `/api/todo` (singular): Ambiguous for single vs. collection
- `/api/v1/todos` (versioned): Not needed for Phase II scope

### 10. ID Parameter Type

**Decision**: Use FastAPI Path parameter with int type validation

**Rationale**:
- Automatic type conversion from string to int
- Automatic 422 validation error for non-numeric input
- Clean endpoint definitions

**Example**:
```python
@app.get("/api/todos/{todo_id}")
async def get_todo(todo_id: int):
    # FastAPI validates todo_id is int automatically
```

## Error Handling Strategy

### Exception Hierarchy

```
TodoError (base exception)
├── ValidationError
│   ├── EmptyInputError
│   └── InvalidDataError
├── NotFoundError
│   └── TodoNotFoundError
└── RepositoryError
    └── ConcurrentModificationError
```

### Error Cases and HTTP Status Codes

| Scenario | Exception | HTTP Status | Response Format |
|----------|-----------|-------------|-----------------|
| Empty title/description | EmptyInputError | 422 | `{"detail": "field cannot be empty"}` |
| Invalid ID format | ValidationError | 422 | `{"detail": "field must be an integer"}` |
| Non-existent todo ID | TodoNotFoundError | 404 | `{"detail": "Todo with ID {id} not found"}` |
| Missing required field | ValidationError | 422 | `{"detail": "field required"}` |
| Unexpected server error | RepositoryError | 500 | `{"detail": "Internal server error"}` |
| Validation failure | Pydantic ValidationError | 422 | `{"detail": "Human-readable error message"}` |

## API Contracts

### Create Todo

**Endpoint**: `POST /api/todos`

**Request**:
```json
{
  "title": "string (1-100 chars)",
  "description": "string (1-280 chars)"
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "title": "string",
  "description": "string",
  "status": "incomplete"
}
```

### List All Todos

**Endpoint**: `GET /api/todos`

**Response** (200 OK):
```json
[
  {
    "id": 1,
    "title": "string",
    "description": "string",
    "status": "incomplete"
  }
]
```

### Get Single Todo

**Endpoint**: `GET /api/todos/{todo_id}`

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "string",
  "description": "string",
  "status": "incomplete"
}
```

**Error** (404 Not Found):
```json
{
  "detail": "Todo with ID 999 not found"
}
```

### Update Todo (Partial - PATCH)

**Endpoint**: `PATCH /api/todos/{todo_id}`

**Request** (optional):
```json
{
  "title": "string (optional)",
  "description": "string (optional)",
  "status": "complete|incomplete (optional)"
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "string",
  "description": "string",
  "status": "complete"
}
```

### Replace Todo (Full - PUT)

**Endpoint**: `PUT /api/todos/{todo_id}`

**Request** (all fields required):
```json
{
  "title": "string (1-100 chars)",
  "description": "string (1-280 chars)",
  "status": "complete|incomplete"
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "string",
  "description": "string",
  "status": "incomplete"
}
```

### Delete Todo

**Endpoint**: `DELETE /api/todos/{todo_id}`

**Response** (204 No Content): Empty response body

## Quickstart

### Prerequisites

- Python 3.13+
- UV package manager (for dependency management)

### Setup

```bash
# Navigate to project root
cd E:\hackahton2\evolution-of-todo

# Create Phase II directory structure
mkdir -p src/phase2/{models,services,repository,api,utils}

# Initialize UV project
uv init

# Add dependencies
uv add fastapi uvicorn[standard] pydantic
uv add --dev pytest pytest-asyncio httpx

# Run the API server
uv run uvicorn src.phase2.main:app --reload

# Or specify a custom port
uv run uvicorn src.phase2.main:app --port 9000 --reload
```

### Accessing API

- **API Endpoints**: http://localhost:8000/api/todos
- **Interactive Documentation**: http://localhost:8000/docs
- **OpenAPI JSON**: http://localhost:8000/openapi.json

### Example Usage

```bash
# Create a todo
curl -X POST http://localhost:8000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Get milk and eggs"}'

# List all todos
curl http://localhost:8000/api/todos

# Get a single todo
curl http://localhost:8000/api/todos/1

# Update a todo (partial)
curl -X PATCH http://localhost:8000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "complete"}'

# Replace a todo (full update)
curl -X PUT http://localhost:8000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Get milk, eggs, and bread", "status": "incomplete"}'

# Delete a todo
curl -X DELETE http://localhost:8000/api/todos/1
```

## Testing Strategy (Optional)

### Unit Tests

Test individual components in isolation:
- Repository layer: test CRUD operations
- Service layer: test business logic
- Models: test validation rules

### Integration Tests

Test API endpoints with TestClient:
- Test each endpoint with valid/invalid inputs
- Verify HTTP status codes
- Verify response structure

### Example Test

```python
# tests/contract/test_todos.py
from fastapi.testclient import TestClient
from src.phase2.main import app

client = TestClient(app)

def test_create_todo():
    response = client.post(
        "/api/todos",
        json={"title": "Test Todo", "description": "Test Description"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Test Todo"
    assert data["status"] == "incomplete"
```

## Next Steps

After this plan is approved:
1. Run `/sp.tasks` to generate implementation tasks
2. Execute tasks via `/sp.implement`
3. Verify against Phase II specification acceptance criteria
4. Test all endpoints with curl or HTTP client
5. Verify CORS headers are present
6. Verify OpenAPI documentation is accessible

## Dependencies and Compatibility

### Python Dependencies

- `fastapi>=0.109.0`: Web framework
- `uvicorn[standard]>=0.27.0`: ASGI server
- `pydantic>=2.5.0`: Data validation
- `uv`: Package manager (external dependency, not in pyproject.toml)

### Development Dependencies (Optional)

- `pytest>=7.4.0`: Testing framework
- `pytest-asyncio>=0.23.0`: Async pytest support
- `httpx>=0.26.0`: Async HTTP client for testing

### Python Version

- Minimum: Python 3.13
- Target: Latest stable (3.13+)

### Platform Compatibility

- Windows 10/11
- macOS 12+ (Monterey)
- Linux (Ubuntu 22.04+)

## Performance Considerations

### Expected Performance

- **Response Time**: <200ms for in-memory operations (excluding network)
- **Startup Time**: <2 seconds to server ready
- **Throughput**: 1000+ requests per second
- **Memory Usage**: <50MB for 1000 todos in memory

### Optimization Strategies

1. In-memory operations are inherently fast
2. Async/await enables concurrent request handling
3. No database queries eliminate I/O bottlenecks
4. Pydantic validation is compiled and highly optimized

## Security Considerations

### Phase II Security Scope

Since Phase II has no authentication or authorization:
- **CORS**: Permissive settings for development (`allow_origins=["*"]`)
- **Input Validation**: Strict Pydantic validation on all inputs
- **Rate Limiting**: Not implemented (not in Phase II scope)
- **HTTPS/TLS**: Not implemented (not in Phase II scope)

### Future Security Needs

- **Phase III+**: May need user authentication and authorization
- **Phase IV+**: May need HTTPS/TLS
- **Phase V+**: May add rate limiting and IP whitelisting

## Observability

### Built-in Observability

- **OpenAPI Documentation**: Available at `/docs` and `/openapi.json`
- **Structured Errors**: JSON error responses with detail field
- **Server Logs**: Uvicorn provides access logs (not persisted per spec)

### Not Implemented (Out of Scope)

- Request logging
- Audit trails
- Metrics collection
- Distributed tracing

These can be added in future phases if needed.

## Deployment Considerations

### Development Deployment

```bash
# Run locally
uv run uvicorn src.phase2.main:app --reload

# Run on custom port
uv run uvicorn src.phase2.main:app --host 0.0.0.0 --port 8000
```

### Production Considerations

For Phase II, production deployment is minimal:
- Single server instance
- No load balancing
- No containerization (can be added in Phase V)
- No database migrations (not applicable)

### Future Deployment Needs

- **Phase III+**: May need multiple instances
- **Phase IV+**: May need load balancer
- **Phase V+**: May add Kubernetes deployment
