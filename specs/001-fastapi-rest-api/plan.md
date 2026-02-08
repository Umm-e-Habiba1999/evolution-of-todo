# Implementation Plan: Phase II - FastAPI REST API with Authentication

**Branch**: `001-fastapi-rest-api` | **Date**: 2026-01-05 | **Spec**: [spec.md](./spec.md)
**Input**: Updated feature specification with JWT authentication

## Summary

Phase II delivers a FastAPI-based REST API with JWT authentication and multi-user data isolation. Authentication is implemented using JWT (JSON Web Tokens) with bcrypt password hashing. The API provides full CRUD operations for todos, with each todo belonging to a specific user. Users can only access their own data, ensuring proper isolation.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: FastAPI, Uvicorn, Pydantic, python-jose, passlib, bcrypt
**Storage**: In-memory Python data structures (no persistence)
**Authentication**: JWT with HS256 algorithm
**Password Hashing**: bcrypt with work factor 12

## Constitution Check

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-Driven Development | ✅ PASS | Following updated spec-first workflow |
| II. Agent Behavior Rules | ✅ PASS | Implementation matches updated spec |
| III. Phase Governance | ✅ PASS | Authentication added to Phase II scope |
| IV. Technology Constraints | ✅ PASS | FastAPI, JWT, bcrypt, in-memory storage |
| V. Quality Principles | ✅ PASS | Clean architecture with separation of concerns |

## Architecture

### Component Diagram

```
┌─────────────────────────────────────────────┐
│              main.py                      │
│   (FastAPI app, CORS, documentation)      │
└──────────────┬──────────────────────────┘
               │
       ┌───────┴───────┐
       ▼               ▼
┌──────────────┐ ┌───────────────┐
│ auth/        │ │ todos/        │
│ endpoints    │ │ endpoints     │
└──────────────┘ └───────────────┘
       │               │
       ▼               ▼
┌─────────────────────────────────────────────┐
│         services/                          │
│   (auth_service, todo_service)             │
└──────────────┬──────────────────────────┘
               │
       ┌───────┴───────┐
       ▼               ▼
┌──────────────┐ ┌───────────────┐
│ repository/  │ │ repository/   │
│ user_repo    │ │ task_repo     │
└──────────────┘ └───────────────┘
       │               │
       ▼               ▼
┌─────────────────────────────────────────────┐
│              models/                        │
│   (user, task, schemas, token)             │
└─────────────────────────────────────────────┘
```

## Technical Decisions

### 1. JWT Authentication

**Decision**: JWT with HS256 for token-based authentication

**Rationale**:
- Stateless authentication suitable for in-memory storage
- Industry standard for REST APIs
- Compact and self-contained tokens
- Easy to implement with python-jose library

**Token Configuration**:
- Access Token: 15 minutes expiration
- Refresh Token: 7 days expiration
- Algorithm: HS256
- Secret: Stored in environment variable

### 2. Password Hashing

**Decision**: bcrypt for password hashing

**Rationale**:
- Industry standard for password storage
- Built-in salt generation
- Adjustable work factor (using 12)
- Well-maintained passlib library

### 3. User Data Isolation

**Decision**: All todo endpoints require user_id in path and validate against authenticated user

**Rationale**:
- RESTful URL structure
- Clear ownership semantics
- Returns 404 (not 403) for other users' resources for security
- JWT claims contain user_id for validation

### 4. Token Storage

**Decision**: Refresh tokens stored in-memory

**Rationale**:
- Server restart clears all tokens (acceptable for Phase II)
- Simple implementation
- Consistent with in-memory storage approach

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register new user |
| POST | `/api/auth/login` | Login, get tokens |
| POST | `/api/auth/refresh` | Refresh access token |
| POST | `/api/auth/logout` | Logout |

### Todos (require Bearer token)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/{user_id}/tasks` | Create task |
| GET | `/api/{user_id}/tasks` | List tasks |
| GET | `/api/{user_id}/tasks/{task_id}` | Get task |
| PUT | `/api/{user_id}/tasks/{task_id}` | Replace task |
| PATCH | `/api/{user_id}/tasks/{task_id}` | Update task |
| DELETE | `/api/{user_id}/tasks/{task_id}` | Delete task |
| PATCH | `/api/{user_id}/tasks/{task_id}/complete` | Mark complete |

## Dependencies

```txt
fastapi>=0.109.0
uvicorn[standard]>=0.27.0
pydantic>=2.5.0
python-jose[cryptography]>=3.3.0
passlib[bcrypt]>=1.7.4
```

## Quickstart

```bash
# Install dependencies
uv add fastapi uvicorn pydantic python-jose passlib bcrypt

# Run the API server
uv run uvicorn src.phase2.main:app --reload

# Run on custom port
uv run uvicorn src.phase2.main:app --port 8000 --reload
```

### Accessing API

- **API Endpoints**: http://localhost:8000/api/
- **Interactive Documentation**: http://localhost:8000/docs
- **OpenAPI JSON**: http://localhost:8000/openapi.json

### Example Usage

```bash
# Register a new user
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "john", "email": "john@example.com", "password": "secret123"}'

# Login (get tokens)
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username_or_email": "john", "password": "secret123"}'

# Create a task (replace TOKEN with access token)
curl -X POST http://localhost:8000/api/1/tasks \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Get milk and eggs"}'

# List tasks
curl http://localhost:8000/api/1/tasks \
  -H "Authorization: Bearer TOKEN"
```
