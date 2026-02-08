# Feature Specification: Phase II - FastAPI REST API with Authentication

**Feature Branch**: `001-fastapi-rest-api`
**Created**: 2026-01-01
**Status**: Draft
**Input**: User description: "phase-ii" + authentication requirements

## Overview

Phase II delivers a REST API interface for the todo application with JWT authentication and multi-user support. The API provides HTTP endpoints for all CRUD operations while maintaining in-memory storage. Authentication is implemented using JWT (JSON Web Tokens) with secure password hashing.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - User Registration (Priority: P1)

As a new user, I want to register an account so that I can access the todo API.

**Why this priority**: Registration is the entry point for all users. Without it, users cannot access the system.

**Independent Test**: Can be fully tested by sending POST request to register with valid credentials and verifying account creation.

**Acceptance Scenarios**:

1. **Given** the API is running, **When** a client sends a POST request with username, email, and password, **Then** the system creates a new user and returns HTTP 201 status with user info (excluding password).

2. **Given** the API is running, **When** a client sends a POST request with an existing username, **Then** the system returns HTTP 409 status with error indicating username exists.

3. **Given** the API is running, **When** a client sends a POST request with invalid email format, **Then** the system returns HTTP 422 status with validation error.

---

### User Story 2 - User Login (Priority: P1)

As a registered user, I want to log in with my credentials so that I can access the todo API.

**Why this priority**: Login is required for authentication and obtaining JWT tokens.

**Independent Test**: Can be fully tested by sending POST request with valid credentials and verifying JWT token response.

**Acceptance Scenarios**:

1. **Given** a user account exists, **When** the client sends a POST request with correct username/email and password, **Then** the system returns HTTP 200 status with access token and refresh token.

2. **Given** a user account exists, **When** the client sends a POST request with incorrect password, **Then** the system returns HTTP 401 status with authentication error.

3. **Given** a user account exists, **When** the client sends a POST request with non-existent username/email, **Then** the system returns HTTP 401 status with authentication error.

---

### User Story 3 - Token Refresh (Priority: P2)

As an authenticated user, I want to refresh my access token so that I can continue using the API without re-login.

**Why this priority**: Access tokens expire; refresh mechanism maintains user sessions.

**Independent Test**: Can be fully tested by using a valid refresh token to obtain new access token.

**Acceptance Scenarios**:

1. **Given** a valid refresh token exists, **When** the client sends a POST request to refresh endpoint, **Then** the system returns HTTP 200 with new access token.

2. **Given** an invalid refresh token, **When** the client sends a POST request, **Then** the system returns HTTP 401 status.

---

### User Story 4 - Create Todo (Priority: P1)

As an authenticated user, I want to create a new todo item via REST API so that I can programmatically add tasks to my todo list.

**Why this priority**: Creating todos is the fundamental capability without which the API has no purpose.

**Independent Test**: Can be fully tested by sending HTTP POST requests to the create endpoint with valid data and a valid JWT token, verifying a new todo is returned with a unique ID and correct attributes.

**Acceptance Scenarios**:

1. **Given** the API is running and user is authenticated, **When** the client sends a POST request with a valid title, description, and Bearer token, **Then** the system returns HTTP 201 status with the created todo including auto-generated ID and incomplete status.

2. **Given** the API is running and user is authenticated, **When** the client sends a POST request without authentication token, **Then** the system returns HTTP 401 status with error details.

3. **Given** the API is running and user is authenticated, **When** the client sends a POST request with missing required fields (title or description), **Then** the system returns HTTP 422 status with validation error details.

---

### User Story 5 - List My Todos (Priority: P1)

As an authenticated user, I want to retrieve all my todo items via REST API so that I can display my current todo list.

**Why this priority**: Listing todos is essential for users to see their tasks.

**Independent Test**: Can be fully tested by creating multiple todos and sending GET requests with valid token, verifying only user's own todos are returned.

**Acceptance Scenarios**:

1. **Given** the API is running with no todos for the authenticated user, **When** the client sends a GET request with Bearer token, **Then** the system returns HTTP 200 status with an empty list.

2. **Given** the API has multiple todos for different users, **When** the authenticated client sends a GET request, **Then** the system returns only the authenticated user's todos.

3. **Given** the API has todos for the authenticated user, **When** the client sends a GET request without token, **Then** the system returns HTTP 401 status.

---

### User Story 6 - Update Todo (Priority: P1)

As an authenticated user, I want to update my existing todo items via REST API so that I can modify task details.

**Why this priority**: Users need the ability to correct mistakes and refine task details.

**Independent Test**: Can be fully tested by creating a todo, sending a PUT/PATCH request with valid data and token, and verifying the modified todo contains new values and belongs to the user.

**Acceptance Scenarios**:

1. **Given** the API has at least one todo for the authenticated user, **When** the client sends a PUT request with valid ID, token, and updated fields, **Then** the system returns HTTP 200 status with the updated todo.

2. **Given** the API has todos for other users, **When** the authenticated client sends an update request for another user's todo, **Then** the system returns HTTP 404 status (not found - user cannot access).

3. **Given** the API has todos, **When** the client sends an update request without token, **Then** the system returns HTTP 401 status.

---

### User Story 7 - Delete Todo (Priority: P1)

As an authenticated user, I want to delete my todo items via REST API so that I can remove completed or unwanted tasks.

**Why this priority**: Task deletion maintains list relevance.

**Independent Test**: Can be fully tested by creating multiple todos, sending DELETE request for one with token, and verifying it no longer appears while others remain.

**Acceptance Scenarios**:

1. **Given** the API has at least one todo for the authenticated user, **When** the client sends a DELETE request with valid ID and Bearer token, **Then** the system returns HTTP 204 status and the todo is removed.

2. **Given** the API has multiple todos for the authenticated user, **When** the client deletes one todo, **Then** all other todos remain unchanged.

3. **Given** the API has todos for other users, **When** the authenticated client sends a DELETE request for another user's todo, **Then** the system returns HTTP 404 status.

---

### User Story 8 - Mark Todo Complete/Incomplete (Priority: P1)

As an authenticated user, I want to change todo status via REST API so that I can track task completion progress.

**Why this priority**: Status tracking is essential for todo list functionality.

**Independent Test**: Can be fully tested by creating a todo, sending status change request, verifying the status updates.

**Acceptance Scenarios**:

1. **Given** the API has at least one incomplete todo for the authenticated user, **When** the client sends a PATCH request to mark it complete, **Then** the system returns HTTP 200 status with the todo showing status as complete.

2. **Given** the API has at least one complete todo for the authenticated user, **When** the client sends a request to mark it incomplete, **Then** the system returns HTTP 200 status with the todo showing status as incomplete.

3. **Given** the API has todos for other users, **When** the authenticated client attempts to change status for another user's todo, **Then** the system returns HTTP 404 status.

---

### User Story 9 - Retrieve Single Todo (Priority: P2)

As an authenticated user, I want to fetch a specific todo item by ID via REST API so that I can display or edit individual tasks.

**Why this priority**: Retrieving individual todos is useful for detailed views.

**Independent Test**: Can be fully tested by creating multiple todos, sending GET request with specific ID and token, verifying only that todo is returned.

**Acceptance Scenarios**:

1. **Given** the API has at least one todo for the authenticated user, **When** the client sends a GET request with a valid ID and Bearer token, **Then** the system returns HTTP 200 status with the requested todo.

2. **Given** the API has todos for other users, **When** the authenticated client sends a GET request for another user's todo, **Then** the system returns HTTP 404 status.

---

### Edge Cases

- **Invalid ID format**: When the client sends a non-numeric or malformed ID parameter, the system MUST return HTTP 422 status.

- **ID out of range**: When the client sends a valid numeric format but no todo exists with that ID for the user, the system MUST return HTTP 404 status.

- **Empty request body**: When the client sends a POST/PUT/PATCH request with empty or null request body, the system MUST return HTTP 422 status.

- **Unexpected fields**: When the client sends requests with additional fields not in the specification, the system MUST ignore those fields.

- **Expired token**: When the client sends an expired JWT access token, the system MUST return HTTP 401 status.

- **Invalid token format**: When the client sends a malformed JWT token, the system MUST return HTTP 401 status.

- **User isolation**: Users can only access their own todos. No user can access, modify, or delete another user's todos.

## Requirements *(mandatory)*

### Functional Requirements

#### Authentication (NEW)

- **FR-A001**: The system MUST provide user registration endpoint with username, email, and password.

- **FR-A002**: The system MUST validate email format during registration.

- **FR-A003**: The system MUST hash passwords using bcrypt before storage.

- **FR-A004**: The system MUST reject duplicate usernames during registration (HTTP 409).

- **FR-A005**: The system MUST provide login endpoint returning JWT access token and refresh token.

- **FR-A006**: The system MUST validate credentials during login (HTTP 401 for invalid).

- **FR-A007**: The system MUST provide token refresh endpoint using refresh token.

- **FR-A008**: The system MUST use JWT with HS256 algorithm for token signing.

- **FR-A009**: Access tokens MUST expire after 15 minutes.

- **FR-A010**: Refresh tokens MUST expire after 7 days.

- **FR-A011**: The system MUST require Bearer token authentication for all todo endpoints.

- **FR-A012**: Invalid or expired tokens MUST return HTTP 401 status.

#### Todo CRUD

- **FR-001**: The system MUST provide a REST API interface that responds to HTTP requests and returns JSON-formatted responses.

- **FR-002**: The system MUST support POST endpoint for creating new todos with required fields (title, description).

- **FR-003**: The system MUST support GET endpoint for retrieving authenticated user's todos.

- **FR-004**: The system MUST support GET endpoint with ID parameter for retrieving a single todo belonging to the authenticated user.

- **FR-005**: The system MUST support PUT endpoint for updating an entire todo by ID (all fields required).

- **FR-006**: The system MUST support PATCH endpoint for partial updates to a todo by ID.

- **FR-007**: The system MUST support DELETE endpoint for removing a todo by ID.

- **FR-008**: The system MUST support PATCH endpoint for marking todos as complete or incomplete.

- **FR-009**: The system MUST store all todos in memory using in-memory data structures.

- **FR-010**: The system MUST assign each todo a unique integer ID starting at 1 and incrementing.

- **FR-011**: The system MUST validate all input data and return appropriate HTTP status codes.

- **FR-012**: The system MUST include CORS support to allow cross-origin requests.

- **FR-013**: The system MUST provide API documentation endpoint.

- **FR-014**: The system MUST handle server startup errors gracefully.

- **FR-015**: The system MUST support running on a configurable port (default: 8000).

#### Data Isolation (NEW)

- **FR-DI001**: Each todo MUST be associated with a user_id (owner).

- **FR-DI002**: Users can only access their own todos.

- **FR-DI003**: API endpoints MUST filter queries by authenticated user's ID.

- **FR-DI004**: Attempting to access another user's todos MUST return HTTP 404 (not HTTP 403) for security.

### Key Entities

- **User**: Represents a user account with the following attributes:
  - `id`: Integer, unique, auto-incremented
  - `username`: String, unique, 3-50 characters, required
  - `email`: String, unique, valid email format, required
  - `password_hash`: String, bcrypt hash, required (never exposed)

- **Todo**: Represents a single todo item with the following attributes:
  - `id`: Integer, unique within user scope, auto-incremented starting at 1
  - `user_id`: Integer, references User.id, required
  - `title`: String, 1-100 characters, required
  - `description`: String, 1-280 characters, required
  - `status`: Enum, either "complete" or "incomplete", defaults to "incomplete"

### Data Model Constraints

| Field | Type | Constraints | Default |
|-------|------|-------------|---------|
| **User** |
| id | integer | unique, positive, sequential, auto-assigned | N/A |
| username | string | 3-50 chars, unique, required, alphanumeric | N/A |
| email | string | valid email format, unique, required | N/A |
| password_hash | string | bcrypt hash, required | N/A |
| **Todo** |
| id | integer | unique per user, positive, sequential, auto-assigned | N/A |
| user_id | integer | references User.id, required | N/A |
| title | string | 1-100 chars, required | N/A |
| description | string | 1-280 chars, required | N/A |
| status | enum | "complete" or "incomplete" | "incomplete" |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully register accounts via API.

- **SC-002**: Users can successfully log in and receive JWT tokens.

- **SC-003**: Authenticated users can create, read, update, and delete their own todos.

- **SC-004**: Users cannot access other users' todos (data isolation verified).

- **SC-005**: All todo endpoints require valid JWT token (401 returned otherwise).

- **SC-006**: Clients can refresh access tokens using valid refresh tokens.

- **SC-007**: API handles 1000 concurrent requests per second.

- **SC-008**: All API responses are valid JSON format.

- **SC-009**: API returns appropriate HTTP status codes for all scenarios.

## Out of Scope (Strict Constraints)

The following are explicitly NOT part of Phase II:

- **Persistence**: No file I/O, database storage, or data persistence beyond in-memory
- **Token Revocation**: No token blacklist or revocation list
- **Password Reset**: No email-based password reset
- **OAuth/Social Login**: No third-party authentication providers
- **Advanced API Features**: No pagination, filtering, sorting, search, or bulk operations
- **Web Client**: No HTML interface, JavaScript frontend
- **Real-time Updates**: No WebSockets or SSE
- **Rate Limiting**: No request throttling
- **Admin Features**: No user management by administrators

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register a new user |
| POST | `/api/auth/login` | Login and get tokens |
| POST | `/api/auth/refresh` | Refresh access token |
| POST | `/api/auth/logout` | Logout (client-side token removal) |

### Todos (all require Bearer token)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/{user_id}/tasks` | Create a new task |
| GET | `/api/{user_id}/tasks` | List all tasks for user |
| GET | `/api/{user_id}/tasks/{task_id}` | Get single task |
| PUT | `/api/{user_id}/tasks/{task_id}` | Replace task |
| PATCH | `/api/{user_id}/tasks/{task_id}` | Partial update task |
| DELETE | `/api/{user_id}/tasks/{task_id}` | Delete task |
| PATCH | `/api/{user_id}/tasks/{task_id}/complete` | Mark task complete |

## Constitution Compliance

This specification complies with the Evolution of Todo Constitution:

- **Spec-Driven Development**: This spec defines WHAT Phase II delivers before implementation
- **Agent Behavior Rules**: Implementation MUST follow this specification exactly
- **Phase Governance**: Phase II scope is strictly defined
- **Technology Constraints**: FastAPI for REST API; in-memory storage; JWT auth; Python 3.13+
- **Quality Principles**: Clean architecture with clear separation of concerns

## Assumptions

- Phase I CLI application remains unchanged
- Phase II code resides in separate directory structure (src/phase2/)
- Clients send HTTP requests using standard methods
- Clients can parse JWT tokens
- API runs on a single server instance
- In-memory storage is cleared when server terminates

## Acceptance Checklist

Before Phase II is considered complete, all of the following MUST be verified:

### Authentication

- [ ] User can register with username, email, password
- [ ] Registration rejects duplicate usernames (HTTP 409)
- [ ] Registration validates email format (HTTP 422)
- [ ] User can login with credentials
- [ ] Login rejects invalid credentials (HTTP 401)
- [ ] Login returns JWT access and refresh tokens
- [ ] User can refresh access token
- [ ] Expired tokens are rejected (HTTP 401)
- [ ] Invalid tokens are rejected (HTTP 401)

### Todo CRUD

- [ ] Authenticated user can create todo (POST)
- [ ] Unauthenticated request rejected (HTTP 401)
- [ ] User can list their todos (GET)
- [ ] User sees only their own todos (isolation)
- [ ] User can get single todo by ID
- [ ] User cannot access other users' todos (HTTP 404)
- [ ] User can update their todo (PUT/PATCH)
- [ ] User can delete their todo (DELETE)
- [ ] User cannot modify other users' todos (HTTP 404)
- [ ] User can mark todo complete/incomplete

### General

- [ ] All endpoints return JSON responses
- [ ] CORS headers are present
- [ ] API documentation accessible
- [ ] No Phase I files modified
- [ ] All Phase II code in src/phase2/
