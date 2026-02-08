# Phase II REST API Documentation

Complete API reference for the Todo REST API with Authentication.

## Base URL

**Local**: `http://localhost:8000`
**Production**: `Managed via Deployment`

## Authentication

Phase II implements **JWT (JSON Web Token)** authentication.

All endpoints except `register` and `login` require a Bearer token in the Authorization header.

```
Authorization: Bearer <your_access_token>
```

---

## Authentication Endpoints

### 1. Register User
**Endpoint**: `POST /api/auth/register`
**Request**: `username`, `email`, `password`
**Response**: `201 Created` with user info.

### 2. Login
**Endpoint**: `POST /api/auth/login`
**Request**: `username_or_email`, `password`
**Response**: `200 OK` with `access_token` and `refresh_token`.

### 3. Refresh Token
**Endpoint**: `POST /api/auth/refresh`
**Request**: `refresh_token`
**Response**: `200 OK` with new `access_token`.

---

## Task Endpoints (Require Auth)

### 4. Create Task
**Endpoint**: `POST /api/{user_id}/tasks`
**Request**: `title`, `description`
**Response**: `201 Created`

### 5. List Tasks
**Endpoint**: `GET /api/{user_id}/tasks`
**Response**: `200 OK` (Array of tasks)

### 6. Get Task
**Endpoint**: `GET /api/{user_id}/tasks/{task_id}`
**Response**: `200 OK` or `404 Not Found`

### 7. Update Task (PUT/PATCH)
**Endpoint**: `PATCH /api/{user_id}/tasks/{task_id}`
**Response**: `200 OK`

### 8. Mark Complete/Incomplete
**Endpoints**:
- `PATCH /api/{user_id}/tasks/{task_id}/complete`
- `PATCH /api/{user_id}/tasks/{task_id}/incomplete`

### 9. Delete Task
**Endpoint**: `DELETE /api/{user_id}/tasks/{task_id}`
**Response**: `204 No Content`

---

## Security Note
**User Isolation**: Users are strictly isolated. A user cannot access, modify, or delete tasks belonging to another user. Attempting to access another user's task ID returns a `404 Not Found` for security.

## Database
Backend uses **SQLModel** with **Neon PostgreSQL** (persistence layer).
