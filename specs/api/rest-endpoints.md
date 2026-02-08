# REST API Endpoints Specification

**Feature Branch**: `001-fastapi-rest-api`
**Created**: 2026-01-05
**Status**: Active
**Part of**: Phase II - FastAPI REST API

## Authentication Endpoints

### POST /api/auth/register

Register a new user account.

**Request**:
```json
{
  "username": "string",
  "email": "string",
  "password": "string"
}
```

**Response**: 201 Created
```json
{
  "id": 1,
  "username": "string",
  "email": "string"
}
```

**Errors**:
- 409 Conflict: Username or email already exists
- 422 Unprocessable Entity: Validation error

---

### POST /api/auth/login

Authenticate and receive JWT tokens.

**Request**:
```json
{
  "username_or_email": "string",
  "password": "string"
}
```

**Response**: 200 OK
```json
{
  "access_token": "string",
  "refresh_token": "string",
  "token_type": "bearer",
  "expires_in": 900
}
```

**Errors**:
- 401 Unauthorized: Invalid credentials

---

### POST /api/auth/refresh

Refresh access token using refresh token.

**Request**:
```json
{
  "refresh_token": "string"
}
```

**Response**: 200 OK
```json
{
  "access_token": "string",
  "token_type": "bearer",
  "expires_in": 900
}
```

**Errors**:
- 401 Unauthorized: Invalid or expired refresh token

---

### POST /api/auth/logout

Logout (client-side token cleanup).

**Request**:
```json
{
  "refresh_token": "string"
}
```

**Response**: 200 OK
```json
{
  "message": "Successfully logged out"
}
```

---

## Todo Endpoints

All todo endpoints require:
- JWT Bearer token in `Authorization` header
- Token user_id must match `{user_id}` in URL path

### POST /api/{user_id}/tasks

Create a new task for the authenticated user.

**Request**:
```json
{
  "title": "string (1-100 chars)",
  "description": "string (1-280 chars)"
}
```

**Response**: 201 Created
```json
{
  "id": 1,
  "user_id": 1,
  "title": "string",
  "description": "string",
  "status": "incomplete"
}
```

**Errors**:
- 401 Unauthorized: Missing or invalid token
- 404 Not Found: user_id doesn't match authenticated user

---

### GET /api/{user_id}/tasks

List all tasks for the authenticated user.

**Response**: 200 OK
```json
[
  {
    "id": 1,
    "user_id": 1,
    "title": "string",
    "description": "string",
    "status": "incomplete"
  }
]
```

**Errors**:
- 401 Unauthorized: Missing or invalid token
- 404 Not Found: user_id doesn't match authenticated user

---

### GET /api/{user_id}/tasks/{task_id}

Get a specific task by ID.

**Response**: 200 OK
```json
{
  "id": 1,
  "user_id": 1,
  "title": "string",
  "description": "string",
  "status": "incomplete"
}
```

**Errors**:
- 401 Unauthorized: Missing or invalid token
- 404 Not Found: Task not found or belongs to another user

---

### PUT /api/{user_id}/tasks/{task_id}

Replace an entire task.

**Request**:
```json
{
  "title": "string (1-100 chars)",
  "description": "string (1-280 chars)",
  "status": "complete" | "incomplete"
}
```

**Response**: 200 OK
```json
{
  "id": 1,
  "user_id": 1,
  "title": "string",
  "description": "string",
  "status": "complete"
}
```

**Errors**:
- 401 Unauthorized: Missing or invalid token
- 404 Not Found: Task not found or belongs to another user
- 422 Unprocessable Entity: Validation error

---

### PATCH /api/{user_id}/tasks/{task_id}

Partially update a task.

**Request** (all fields optional):
```json
{
  "title": "string (1-100 chars)",
  "description": "string (1-280 chars)",
  "status": "complete" | "incomplete"
}
```

**Response**: 200 OK
```json
{
  "id": 1,
  "user_id": 1,
  "title": "string",
  "description": "string",
  "status": "complete"
}
```

**Errors**:
- 401 Unauthorized: Missing or invalid token
- 404 Not Found: Task not found or belongs to another user
- 422 Unprocessable Entity: Validation error

---

### DELETE /api/{user_id}/tasks/{task_id}

Delete a task.

**Response**: 204 No Content

**Errors**:
- 401 Unauthorized: Missing or invalid token
- 404 Not Found: Task not found or belongs to another user

---

### PATCH /api/{user_id}/tasks/{task_id}/complete

Mark a task as complete.

**Response**: 200 OK
```json
{
  "id": 1,
  "user_id": 1,
  "title": "string",
  "description": "string",
  "status": "complete"
}
```

**Errors**:
- 401 Unauthorized: Missing or invalid token
- 404 Not Found: Task not found or belongs to another user

---

## Error Response Format

All errors follow this format:

```json
{
  "detail": "Human-readable error message"
}
```

### HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 404 | Not Found |
| 409 | Conflict |
| 422 | Unprocessable Entity |
| 500 | Internal Server Error |
