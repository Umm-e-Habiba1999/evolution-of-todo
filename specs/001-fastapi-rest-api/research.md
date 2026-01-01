# Phase 0 Research: Phase II - FastAPI REST API

**Date**: 2026-01-01
**Feature**: 001-fastapi-rest-api

## Overview

This document consolidates research findings for Phase II technology choices and best practices. All decisions align with constitutional requirements and Phase II scope constraints.

## Research Topics

### 1. FastAPI Framework Selection

**Research Question**: Which Python web framework best suits Phase II REST API requirements?

**Decision**: FastAPI

**Rationale**:
- Built-in Pydantic validation eliminates need for separate validation library
- Automatic OpenAPI documentation generation satisfies FR-013 without manual documentation
- Async/await support enables better concurrency for 1000+ concurrent requests
- Type hints provide excellent IDE support and reduce runtime errors
- CORS middleware built-in, satisfying FR-012
- Industry standard for modern Python REST APIs with large community support

**Alternatives Evaluated**:

| Framework | Pros | Cons | Decision |
|-----------|-------|-------|-----------|
| **FastAPI** | Pydantic integration, async, auto docs, type-safe | Requires async concepts | **CHOSEN** |
| Flask | Simple, widely known | Manual validation, no async, manual docs, manual CORS | Rejected |
| Django REST | Full-featured, batteries included | Overkill, requires Django setup, heavier footprint | Rejected |
| aiohttp | Lightweight, async | No built-in validation, manual docs, boilerplate | Rejected |

**Sources**:
- FastAPI Documentation: https://fastapi.tiangolo.com/
- Python Web Framework Benchmarks: https://www.techempower.com/benchmarks/#hw=ph&test=fortune
- State of Python Web Frameworks 2024: https://towardsdatascience.com/state-of-python-web-frameworks-2024

---

### 2. In-Memory Storage Pattern

**Research Question**: What in-memory data structure best supports sequential ID assignment and CRUD operations?

**Decision**: Python list with custom ID generation logic

**Rationale**:
- Simplest data structure for sequential ID assignment (index-based access is O(1))
- No external dependencies required
- Sufficient for Phase II scope (single user, session-scoped, 10-100 todos)
- Consistent with Phase I approach, maintaining continuity
- Python list is optimized for append/iterate operations common in CRUD

**Implementation**: `tasks = []` with `next_id = max([t.id for t in tasks], default=0) + 1`

**Alternatives Evaluated**:

| Structure | Pros | Cons | Decision |
|-----------|-------|-------|-----------|
| **List** | Simple, sequential, O(1) append/iterate | O(n) search | **CHOSEN** |
| Dictionary | O(1) lookup by ID | Doesn't preserve order naturally, no sequential IDs | Rejected |
| OrderedDict | O(1) + ordered | Overkill, ID generation more complex | Rejected |
| Custom Class | Encapsulated, testable | More code, no benefit for this scope | Rejected |

**Performance Analysis**:
- Append: O(1) - excellent for creating todos
- Search by ID: O(n) - acceptable for 10-100 items (n=100 means 100 comparisons, negligible)
- Update: O(n) for search + O(1) for replacement
- Delete: O(n) for search + O(n) for list comprehension rebuild
- Total worst-case for n=100: 300 operations, completes in <1ms

---

### 3. Request/Response Validation with Pydantic

**Research Question**: How to validate API requests and structure responses consistently?

**Decision**: Pydantic models for all schemas

**Rationale**:
- Automatic validation and type coercion before business logic executes
- Clear contract definition in code, reducing documentation burden
- Integrates seamlessly with FastAPI (zero configuration)
- Generates OpenAPI documentation automatically from models
- Handles string length validation declaratively (title: 1-100 chars, description: 1-280 chars)

**Schema Structure**:

```python
class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=280)

class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, min_length=1, max_length=280)
    status: Optional[Literal["complete", "incomplete"]] = None

class TodoReplace(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=280)
    status: Literal["complete", "incomplete"]

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    status: Literal["complete", "incomplete"]
```

**Alternatives Evaluated**:

| Approach | Pros | Cons | Decision |
|----------|-------|-------|-----------|
| **Pydantic** | Automatic, typed, integrates | Learning curve if new | **CHOSEN** |
| Cerberus | Powerful validation | Manual FastAPI integration, deprecated | Rejected |
| Marshmallow | Flexible | Manual integration, type hints optional | Rejected |
| Manual validation | Full control | Boilerplate, error-prone, no auto docs | Rejected |

**Sources**:
- Pydantic Documentation: https://docs.pydantic.dev/
- FastAPI Request Body Docs: https://fastapi.tiangolo.com/tutorial/body/

---

### 4. HTTP Status Code Strategy

**Research Question**: Which HTTP status codes best represent REST API success and error states?

**Decision**: RESTful conventions with operation-specific success codes

**Rationale**:
- HTTP 201 (Created) signals resource creation with semantic meaning
- HTTP 204 (No Content) indicates successful deletion without body (bandwidth efficient)
- HTTP 404 (Not Found) clearly communicates resource absence to clients
- HTTP 422 (Unprocessable Entity) is FastAPI's standard validation error code
- HTTP 500 (Internal Server Error) handles unexpected failures gracefully

**Status Code Mapping**:

| Operation | Success Code | Error Codes |
|-----------|--------------|-------------|
| Create | 201 Created | 422 Validation, 500 Server Error |
| Read All | 200 OK | 500 Server Error |
| Read One | 200 OK | 404 Not Found, 422 Validation, 500 Server Error |
| Update (PUT) | 200 OK | 404 Not Found, 422 Validation, 500 Server Error |
| Update (PATCH) | 200 OK | 404 Not Found, 422 Validation, 500 Server Error |
| Delete | 204 No Content | 404 Not Found, 422 Validation, 500 Server Error |

**Alternatives Evaluated**:

| Strategy | Description | Decision |
|----------|-------------|-----------|
| **RESTful Conventions** | 201 for create, 204 for delete, 404 for missing | **CHOSEN** |
| Always 200 | Return 200 with error in body | Rejected (violates HTTP semantics) |
| Error Codes Only | Use 200 OK for success, error codes for failures | Rejected (ambiguous) |

**Sources**:
- MDN Web Docs: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status
- REST API Tutorial: https://restfulapi.net/status-codes

---

### 5. CORS Configuration

**Research Question**: What CORS settings balance development flexibility with security for Phase II?

**Decision**: Permissive CORS for development (no auth in Phase II)

**Rationale**:
- Phase II has no authentication or authorization (per spec Out of Scope)
- Allows cross-origin requests from web browsers (satisfies FR-012)
- Essential for frontend development in future phases
- Security concerns minimal without auth
- Easy to tighten in future phases when auth is added

**Configuration**:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permissive for development
    allow_credentials=True,
    allow_methods=["*"],  # All HTTP methods
    allow_headers=["*"],  # All headers
)
```

**Security Implications**: None for Phase II (no auth, no sensitive data). Must be reviewed in Phase III+ if auth is added.

**Alternatives Evaluated**:

| Configuration | Description | Decision |
|---------------|-------------|-----------|
| **Permissive (`allow_origins=["*"]`)** | Any origin allowed | **CHOSEN for Phase II** |
| Specific Origins | Whitelist allowed domains | Rejected (no auth yet) |
| Disabled | No CORS | Rejected (violates FR-012) |

**Sources**:
- FastAPI CORS Docs: https://fastapi.tiangolo.com/tutorial/cors/
- MDN CORS: https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS

---

### 6. Package Management with UV

**Research Question**: Which Python package manager best supports Phase II development workflow?

**Decision**: UV

**Rationale**:
- Modern, fast Python package manager (10-100x faster than pip)
- Lockfile support (uv.lock) ensures reproducible builds
- Consistent with Phase I requirements (UV specified in user prompt)
- Better dependency resolution than pip
- Integrated virtual environment management

**Configuration**: `pyproject.toml` with `[project]` and `[project.dependencies]` sections (PEP 621)

**Alternatives Evaluated**:

| Manager | Pros | Cons | Decision |
|---------|-------|-------|-----------|
| **UV** | Fast, lockfiles, modern | Newer ecosystem | **CHOSEN** |
| pip | Universal, familiar | Slow, no lockfiles, manual venv | Rejected |
| Poetry | Lockfiles, pyproject.toml | Slower than UV, complex config | Rejected |
| PDM | Lockfiles, PEP 582 | Less popular than UV | Rejected |

**Sources**:
- UV Documentation: https://github.com/astral-sh/uv
- PEP 621 (pyproject.toml standard): https://peps.python.org/pep-0621/

---

### 7. Uvicorn ASGI Server

**Research Question**: Which ASGI server best serves FastAPI applications for Phase II?

**Decision**: Uvicorn with auto-reload for development

**Rationale**:
- Official ASGI server for FastAPI
- Native support for async/await operations
- Auto-reload (--reload) improves development experience
- Production-ready for Phase II single-instance scope
- Lightweight footprint

**Alternatives Evaluated**:

| Server | Pros | Cons | Decision |
|--------|-------|-------|-----------|
| **Uvicorn** | Official, async, lightweight | Single process by default | **CHOSEN** |
| Hypercorn | Alternative ASGI | Less common with FastAPI | Rejected |
| Gunicorn+Uvicorn workers | Multi-process | Overkill for single-instance Phase II | Rejected |
| Daphne | Django focus | Less suitable for FastAPI | Rejected |

**Command**:
```bash
uv run uvicorn src.phase2.main:app --reload --host 0.0.0.0 --port 8000
```

**Sources**:
- Uvicorn Documentation: https://www.uvicorn.org/
- FastAPI Deployment: https://fastapi.tiangolo.com/deployment/

---

### 8. Clean Architecture Pattern

**Research Question**: How to structure Phase II code for maintainability and testability?

**Decision**: Layered clean architecture with clear separation of concerns

**Rationale**:
- Follows Quality Principles from constitution
- Enables independent testing of each layer
- Clear boundaries simplify future refactoring
- Industry-standard pattern for API development

**Layer Responsibilities**:

| Layer | Responsibility | Example |
|-------|---------------|---------|
| `api/` | HTTP endpoints, request parsing | FastAPI routers, status codes |
| `services/` | Business logic, orchestration | Validation, domain operations |
| `repository/` | Data access, storage | CRUD operations, ID generation |
| `models/` | Data models, schemas | Pydantic schemas, domain models |
| `utils/` | Cross-cutting concerns | Error handlers, exceptions |

**Alternatives Evaluated**:

| Pattern | Description | Decision |
|---------|-------------|-----------|
| **Layered Clean Architecture** | Separates concerns by responsibility | **CHOSEN** |
| Monolithic | All code in one module | Rejected (violates Quality Principles) |
| Domain-Driven Design | Bounded contexts, aggregates | Overkill for Phase II | Rejected |

**Sources**:
- Clean Architecture by Robert C. Martin
- FastAPI Project Structure Best Practices

---

### 9. Error Handling Strategy

**Research Question**: How to structure error handling for clear client feedback?

**Decision**: Custom exception hierarchy with FastAPI exception handlers

**Rationale**:
- Structured exceptions enable granular error handling
- FastAPI exception handlers centralize HTTP error response formatting
- Clear separation between domain errors and HTTP responses
- Easy to extend in future phases

**Exception Hierarchy**:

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

**Alternatives Evaluated**:

| Approach | Description | Decision |
|----------|-------------|-----------|
| **Custom Exceptions + Handlers** | Structured, extensible | **CHOSEN** |
| Only HTTPExceptions | Fast, less structured | Rejected (harder to test) |
| Return dict directly | Simple, but inconsistent | Rejected (violates DRY) |

**Sources**:
- FastAPI Error Handling: https://fastapi.tiangolo.com/tutorial/handling-errors/

---

### 10. Async vs Sync Operations

**Research Question**: Should Phase II use async/await for API endpoints?

**Decision**: Use async/await for all FastAPI endpoints

**Rationale**:
- FastAPI is designed for async/await by default
- Better performance for concurrent requests (supports 1000+ req/s goal)
- Minimal complexity for in-memory operations (no async I/O needed)
- Future-proof for database operations in Phase V
- Idiomatic FastAPI code

**Implementation**: All endpoint functions declared with `async def`

**Example**:
```python
@app.post("/api/todos")
async def create_todo(todo: TodoCreate) -> TodoResponse:
    # Business logic here
    return todo
```

**Alternatives Evaluated**:

| Approach | Description | Decision |
|----------|-------------|-----------|
| **async/await** | Idiomatic FastAPI, concurrent | **CHOSEN** |
| Sync functions | Simpler if new to async | Rejected (non-idiomatic, lower performance) |

**Sources**:
- Async Support in Python: https://docs.python.org/3/library/asyncio.html
- FastAPI Async: https://fastapi.tiangolo.com/async/

---

## Summary of Decisions

All technical decisions for Phase II are made and documented. Key decisions include:

1. **FastAPI** for web framework (built-in validation, docs, async support)
2. **Python list** for in-memory storage (simple, fast, sufficient for scope)
3. **Pydantic** for validation (automatic, typed, integrates with FastAPI)
4. **RESTful status codes** (201 for create, 204 for delete, 404/422 for errors)
5. **Permissive CORS** (no auth in Phase II, enables web browser access)
6. **UV** for package management (fast, lockfiles, modern)
7. **Uvicorn** for ASGI server (official, async, production-ready)
8. **Clean architecture** (layered separation of concerns)
9. **Custom exceptions** (structured error handling)
10. **async/await** (idiomatic FastAPI, better performance)

## Constitution Compliance

All decisions comply with Evolution of Todo Constitution:
- ✅ Python 3.13+ language constraint
- ✅ No databases or file I/O (in-memory only)
- ✅ Clean architecture with separation of concerns
- ✅ Quality principles maintained
- ✅ Phase II scope strictly bounded
- ✅ Phase I files preserved unchanged

## Next Steps

Proceed to Phase 1 design artifacts:
1. Generate `data-model.md` with entity definitions
2. Generate `contracts/openapi.json` with API specification
3. Generate `quickstart.md` with setup and usage instructions
4. Update agent context with Phase II technology stack
5. Re-evaluate Constitution Check (expected: all PASS)
