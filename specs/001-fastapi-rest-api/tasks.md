# Tasks: Phase II - FastAPI REST API with Authentication

**Input**: Design documents from `/specs/001-fastapi-rest-api/`
**Prerequisites**: plan.md (required), spec.md (required)

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to
- Include exact file paths in descriptions

---

## Phase 1: Dependencies & Setup

**Purpose**: Add authentication dependencies to the project

- [ ] T001 [SETUP] Add `python-jose[cryptography]` dependency for JWT handling
- [ ] T002 [SETUP] Add `passlib[bcrypt]` dependency for password hashing
- [ ] T003 [SETUP] Create `.env.example` file with JWT_SECRET_KEY placeholder
- [ ] T004 [SETUP] Update `requirements.txt` with new dependencies

---

## Phase 2: Authentication Models

**Purpose**: Create user and token data models

- [ ] T010 [MODEL] Create User dataclass in `src/phase2/models/user.py`
- [ ] T011 [MODEL] Create TokenData Pydantic schema in `src/phase2/models/token.py`
- [ ] T012 [MODEL] Create Auth schemas (RegisterRequest, LoginRequest, TokenResponse) in `src/phase2/models/auth.py`

---

## Phase 3: Authentication Repository

**Purpose**: Create user data access layer

- [ ] T020 [REPO] Create UserRepository class in `src/phase2/repository/user_repository.py`
- [ ] T021 [REPO] Implement `add()` method for user registration
- [ ] T022 [REPO] Implement `get_by_username()` method
- [ ] T023 [REPO] Implement `get_by_email()` method
- [ ] T024 [REPO] Implement `get_by_id()` method
- [ ] T025 [REPO] Implement password hashing with bcrypt
- [ ] T026 [REPO] Implement password verification

---

## Phase 4: Authentication Service

**Purpose**: Create authentication business logic

- [ ] T030 [SVC] Create AuthService class in `src/phase2/services/auth_service.py`
- [ ] T031 [SVC] Implement `register()` method (creates user, returns user info)
- [ ] T032 [SVC] Implement `login()` method (validates credentials, returns tokens)
- [ ] T033 [SVC] Implement `refresh_token()` method (generates new access token)
- [ ] T034 [SVC] Implement JWT token creation (access and refresh)
- [ ] T035 [SVC] Implement JWT token verification and decoding

---

## Phase 5: Authentication Endpoints

**Purpose**: Create API endpoints for authentication

- [ ] T040 [AUTH] Create `src/phase2/api/auth.py` router with prefix `/api/auth`
- [ ] T041 [AUTH] Implement POST `/api/auth/register` endpoint
- [ ] T042 [AUTH] Implement POST `/api/auth/login` endpoint
- [ ] T043 [AUTH] Implement POST `/api/auth/refresh` endpoint
- [ ] T044 [AUTH] Implement POST `/api/auth/logout` endpoint
- [ ] T045 [AUTH] Wire auth router to FastAPI app in `main.py`

---

## Phase 6: JWT Dependency

**Purpose**: Create FastAPI dependency for JWT authentication

- [ ] T050 [DEP] Create `get_current_user()` dependency in `src/phase2/api/deps.py`
- [ ] T051 [DEP] Implement JWT token extraction from Authorization header
- [ ] T052 [DEP] Implement token verification and user lookup
- [ ] T053 [DEP] Return HTTP 401 for invalid/expired tokens

---

## Phase 7: Todo Models Update

**Purpose**: Update todo models to include user_id

- [ ] T060 [MODEL] Update Todo dataclass in `src/phase2/models/todo.py` to include `user_id`
- [ ] T061 [MODEL] Update TodoCreate schema to not require user_id (set from auth)
- [ ] T062 [MODEL] Update TodoResponse schema to include user_id
- [ ] T063 [MODEL] Create TaskCreate schema (renamed from TodoCreate for consistency)

---

## Phase 8: Todo Repository Update

**Purpose**: Update repository for user-scoped operations

- [ ] T070 [REPO] Update TaskRepository in `src/phase2/repository/task_repository.py`
- [ ] T071 [REPO] Modify `add()` to accept user_id parameter
- [ ] T072 [REPO] Modify `get_all()` to filter by user_id
- [ ] T073 [REPO] Modify `get_by_id()` to check ownership
- [ ] T074 [REPO] Modify `update()` to check ownership
- [ ] T075 [REPO] Modify `delete()` to check ownership

---

## Phase 9: Todo Service Update

**Purpose**: Update service layer for authenticated operations

- [ ] T080 [SVC] Update TodoService in `src/phase2/services/todo_service.py`
- [ ] T081 [SVC] Modify all methods to accept user_id from authentication
- [ ] T082 [SVC] Add ownership verification before operations
- [ ] T083 [SVC] Return 404 instead of 403 for other users' resources

---

## Phase 10: Todo Endpoints Update

**Purpose**: Update API endpoints for user isolation

- [ ] T090 [API] Update router prefix to `/api/{user_id}/tasks`
- [ ] T091 [API] Add `user_id` path parameter validation against current user
- [ ] T092 [API] Update POST `/api/{user_id}/tasks` endpoint
- [ ] T093 [API] Update GET `/api/{user_id}/tasks` endpoint
- [ ] T094 [API] Update GET `/api/{user_id}/tasks/{task_id}` endpoint
- [ ] T095 [API] Update PUT `/api/{user_id}/tasks/{task_id}` endpoint
- [ ] T096 [API] Update PATCH `/api/{user_id}/tasks/{task_id}` endpoint
- [ ] T097 [API] Update DELETE `/api/{user_id}/tasks/{task_id}` endpoint
- [ ] T098 [API] Add PATCH `/api/{user_id}/tasks/{task_id}/complete` endpoint
- [ ] T099 [API] Add `get_current_user` dependency to all todo endpoints

---

## Phase 11: Error Handling

**Purpose**: Update error handling for authentication

- [ ] T100 [ERROR] Create `AuthenticationError` exception in `src/phase2/utils/errors.py`
- [ ] T101 [ERROR] Create `DuplicateUserError` exception
- [ ] T102 [ERROR] Add authentication error handler in `main.py`
- [ ] T103 [ERROR] Add exception handler for ExpiredSignatureError

---

## Phase 12: Main Application Update

**Purpose**: Update main.py for authentication

- [ ] T110 [MAIN] Import and wire auth router
- [ ] T111 [MAIN] Update CORS settings if needed
- [ ] T112 [MAIN] Add JWT secret key configuration
- [ ] T113 [MAIN] Update ReDoc HTML with new endpoints

---

## Phase 13: Testing & Validation

**Purpose**: Verify implementation

- [ ] T120 [TEST] Verify registration works with valid data
- [ ] T121 [TEST] Verify duplicate username is rejected
- [ ] T122 [TEST] Verify login works with correct credentials
- [ ] T123 [TEST] Verify login fails with wrong password
- [ ] T124 [TEST] Verify token refresh works
- [ ] T125 [TEST] Verify unauthenticated requests return 401
- [ ] T126 [TEST] Verify user can create task for themselves
- [ ] T127 [TEST] Verify user cannot access other users' tasks (returns 404)
- [ ] T128 [TEST] Verify task ownership is enforced on update/delete
- [ ] T129 [TEST] Verify mark complete works correctly

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|------------|--------|
| Phase 1: Setup | None | Phases 2-13 |
| Phase 2: Auth Models | Phase 1 | Phase 3 |
| Phase 3: Auth Repo | Phase 2 | Phase 4 |
| Phase 4: Auth Service | Phase 3 | Phase 5 |
| Phase 5: Auth Endpoints | Phase 4 | Phase 6 |
| Phase 6: JWT Dep | Phase 5 | Phases 7-10 |
| Phase 7: Todo Models | Phase 1 | Phase 8 |
| Phase 8: Todo Repo | Phase 7 | Phase 9 |
| Phase 9: Todo Service | Phase 8 | Phase 10 |
| Phase 10: Todo Endpoints | Phases 6, 9 | Phase 11 |
| Phase 11: Error Handling | Phase 5 | Phase 12 |
| Phase 12: Main Update | Phases 5, 10, 11 | Phase 13 |
| Phase 13: Testing | Phase 12 | Done |

### Parallel Opportunities

- Phases 2-5 (Authentication) can run sequentially but build on each other
- Phases 7-9 (Todo updates) can run in parallel with Phases 2-5
- Phases 10 and 11 are independent
- Phase 12 requires Phases 5 and 10

---

## Reference Documents

| Document | Path | Purpose |
|----------|------|---------|
| Specification | `specs/001-fastapi-rest-api/spec.md` | User stories, requirements |
| API Endpoints | `specs/api/rest-endpoints.md` | Endpoint details |
| Data Model | `specs/database/schema.md` | Entity definitions |
| Auth Feature | `specs/features/authentication.md` | JWT auth details |
| Task CRUD | `specs/features/task-crud.md` | Task operations |
| Constitution | `.specify/memory/constitution.md` | Governing principles |

---

## Notes

- All new code must be in `src/phase2/` directory
- No modifications to Phase I code
- Use bcrypt for password hashing (never store plain passwords)
- Use HS256 for JWT signing
- Return 404 (not 403) when user tries to access another user's resources
- Access token expires in 15 minutes
- Refresh token expires in 7 days
