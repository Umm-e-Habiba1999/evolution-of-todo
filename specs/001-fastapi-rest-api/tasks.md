# Tasks: Phase II - FastAPI REST API

**Input**: Design documents from `/specs/001-fastapi-rest-api/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, research.md, quickstart.md, contracts/

**Tests**: Tests are NOT required by Phase II specification. Only manual testing via API.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., SETUP, MODEL, US1, US2, etc.)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and dependency configuration

- [X] T001 Create pyproject.toml with [project] section containing name, version, description
- [X] T002 Add FastAPI dependency to pyproject.toml with minimum version 0.109.0
- [X] T003 Add Uvicorn dependency with [standard] extras to pyproject.toml
- [X] T004 Add Pydantic dependency to pyproject.toml with minimum version 2.5.0
- [X] T005 Create src/phase2 directory structure with models/, services/, repository/, api/, utils/ subdirectories
- [X] T006 [P] Create __init__.py files in src/phase2 and all subdirectories

**Checkpoint**: Project structure and dependencies ready

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Data models and repository layer that all user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T007 [P] [MODEL] Create Todo domain model in src/phase2/models/todo.py with id, title, description, status attributes
- [X] T008 [P] [MODEL] Create TodoCreate Pydantic schema in src/phase2/models/schemas.py with title and description fields
- [X] T009 [P] [MODEL] Create TodoUpdate Pydantic schema in src/phase2/models/schemas.py with optional title, description, status fields
- [X] T010 [P] [MODEL] Create TodoReplace Pydantic schema in src/phase2/models/schemas.py with required title, description, status fields
- [X] T011 [P] [MODEL] Create TodoResponse Pydantic schema in src/phase2/models/schemas.py with id, title, description, status fields
- [X] T012 [MODEL] Add Field constraints (min_length, max_length) to Pydantic schemas in src/phase2/models/schemas.py
- [X] T013 [P] [REPO] Implement TaskRepository in src/phase2/repository/todo_repository.py with in-memory tasks list
- [X] T014 [P] [REPO] Implement ID generation logic in src/phase2/repository/todo_repository.py (sequential starting at 1)
- [X] T015 [P] [REPO] Implement add() method in src/phase2/repository/todo_repository.py
- [X] T016 [P] [REPO] Implement get_all() method in src/phase2/repository/todo_repository.py
- [X] T017 [P] [REPO] Implement get_by_id() method in src/phase2/repository/todo_repository.py
- [X] T018 [P] [REPO] Implement update() method in src/phase2/repository/todo_repository.py
- [X] T019 [P] [REPO] Implement delete() method in src/phase2/repository/todo_repository.py
- [X] T020 [P] [REPO] Implement mark_complete() and mark_incomplete() methods in src/phase2/repository/todo_repository.py
- [X] T021 [P] [ERRORS] Create custom exception hierarchy in src/phase2/utils/errors.py (TodoError, ValidationError, NotFoundError)
- [X] T022 [P] [ERRORS] Create specific exception classes in src/phase2/utils/errors.py (EmptyInputError, TodoNotFoundError)

**Checkpoint**: Data models and repository ready - all user story implementations can now begin

---

## Phase 3: User Story 1 - Create Todo (Priority: P1)

**Goal**: Clients can create new todos via POST endpoint

**Independent Test**: Launch API, send POST requests with valid/invalid data, verify todos created with correct IDs

### Implementation for User Story 1

- [X] T030 [US1] Create POST /api/todos endpoint in src/phase2/api/todos.py with TodoCreate request body
- [X] T031 [US1] Integrate repository.add() in POST endpoint to create new todo
- [X] T032 [US1] Return HTTP 201 status with TodoResponse in POST endpoint
- [X] T033 [US1] Wire POST endpoint router to FastAPI app in src/phase2/main.py

**Checkpoint**: User Story 1 complete - todos can be created

---

## Phase 4: User Story 2 - List All Todos (Priority: P1)

**Goal**: Clients can retrieve all todos via GET endpoint

**Independent Test**: Create multiple todos, send GET requests, verify all todos returned with correct data

### Implementation for User Story 2

- [X] T040 [US2] Create GET /api/todos endpoint in src/phase2/api/todos.py
- [X] T041 [US2] Integrate repository.get_all() in GET endpoint to retrieve all todos
- [X] T042 [US2] Return HTTP 200 status with list of TodoResponse in GET endpoint
- [X] T043 [US2] Wire GET endpoint router to FastAPI app in src/phase2/main.py

**Checkpoint**: User Story 2 complete - todos can be listed

---

## Phase 5: User Story 3 - Update Todo (Priority: P1)

**Goal**: Clients can update todos via PUT and PATCH endpoints

**Independent Test**: Create todo, send PUT/PATCH requests with updated data, verify changes persisted

### Implementation for User Story 3

- [X] T050 [US3] Create PUT /api/todos/{todo_id} endpoint in src/phase2/api/todos.py with TodoReplace request body
- [X] T051 [US3] Create PATCH /api/todos/{todo_id} endpoint in src/phase2/api/todos.py with TodoUpdate request body
- [X] T052 [US3] Integrate repository.update() in PUT endpoint with full replacement logic
- [X] T053 [US3] Integrate repository.update() in PATCH endpoint with partial update logic
- [X] T054 [US3] Return HTTP 200 status with updated TodoResponse in both endpoints
- [X] T055 [US3] Return HTTP 404 status when todo_id not found in both endpoints
- [X] T056 [US3] Wire PUT and PATCH endpoint routers to FastAPI app in src/phase2/main.py

**Checkpoint**: User Story 3 complete - todos can be updated

---

## Phase 6: User Story 4 - Delete Todo (Priority: P1)

**Goal**: Clients can delete todos via DELETE endpoint

**Independent Test**: Create multiple todos, delete one, verify it's removed while others remain

### Implementation for User Story 4

- [X] T060 [US4] Create DELETE /api/todos/{todo_id} endpoint in src/phase2/api/todos.py
- [X] T061 [US4] Integrate repository.delete() in DELETE endpoint
- [X] T062 [US4] Return HTTP 204 status (no content) on successful delete
- [X] T063 [US4] Return HTTP 404 status when todo_id not found
- [X] T064 [US4] Wire DELETE endpoint router to FastAPI app in src/phase2/main.py

**Checkpoint**: User Story 4 complete - todos can be deleted

---

## Phase 7: User Story 5 - Mark Todo Complete/Incomplete (Priority: P1)

**Goal**: Clients can change todo status via PATCH/PUT endpoints

**Independent Test**: Create todo, mark complete, verify [X], mark incomplete, verify [ ]

### Implementation for User Story 5

**Note**: Status changes can use existing PUT/PATCH endpoints from User Story 3

- [ ] T070 [US5] Verify PATCH endpoint accepts status field to mark todo complete
- [ ] T071 [US5] Verify PATCH endpoint accepts status field to mark todo incomplete
- [ ] T072 [US5] Verify PUT endpoint accepts status field to change todo status
- [ ] T073 [US5] Return HTTP 404 status when todo_id not found on status change

**Checkpoint**: User Story 5 complete - todo status can be changed

---

## Phase 8: User Story 6 - Retrieve Single Todo (Priority: P2)

**Goal**: Clients can fetch specific todo by ID via GET endpoint

**Independent Test**: Create multiple todos, fetch specific ID, verify only that todo returned

### Implementation for User Story 6

- [X] T080 [US6] Create GET /api/todos/{todo_id} endpoint in src/phase2/api/todos.py
- [X] T081 [US6] Integrate repository.get_by_id() in GET endpoint to retrieve single todo
- [X] T082 [US6] Return HTTP 200 status with TodoResponse in GET endpoint
- [X] T083 [US6] Return HTTP 404 status when todo_id not found
- [X] T084 [US6] Wire GET single todo endpoint router to FastAPI app in src/phase2/main.py

**Checkpoint**: User Story 6 complete - single todos can be retrieved

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: FastAPI app configuration, CORS, error handlers, and final integration

- [X] T090 [POLISH] Create FastAPI app instance in src/phase2/main.py with title and description
- [X] T091 [POLISH] Configure CORS middleware in src/phase2/main.py with permissive settings
- [X] T092 [POLISH] Add exception handler for TodoNotFoundError returning HTTP 404 in src/phase2/main.py
- [X] T093 [POLISH] Add exception handler for ValidationError returning HTTP 422 in src/phase2/main.py
- [X] T094 [POLISH] Add generic exception handler returning HTTP 500 in src/phase2/main.py
- [X] T095 [POLISH] Include all API routers from src/phase2/api/todos.py in FastAPI app
- [X] T096 [POLISH] Add startup code to initialize TaskRepository in src/phase2/main.py

**Checkpoint**: All phases complete - API fully functional

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|------------|--------|
| Phase 1: Setup | None | Phase 2 |
| Phase 2: Foundational | Phase 1 | Phases 3-8 |
| Phase 3: Create Todo | Phase 2 | Phase 9 |
| Phase 4: List Todos | Phase 2 | Phase 9 |
| Phase 5: Update Todo | Phase 2 | Phase 9 |
| Phase 6: Delete Todo | Phase 2 | Phase 9 |
| Phase 7: Mark Status | Phase 5 (uses same endpoints) | Phase 9 |
| Phase 8: Retrieve Single | Phase 2 | Phase 9 |
| Phase 9: Polish | Phases 3-8 | Done |

### Parallel Opportunities

**Within Phase 1 (Setup)**:
- T001-T006 can run in parallel (all different files)

**Within Phase 2 (Foundational)**:
- T007-T022 can all run in parallel (different files, no dependencies)

**Within Phase 3 (US1 - Create)**:
- No parallel opportunities (sequential endpoint wiring)

**Within Phase 4 (US2 - List)**:
- No parallel opportunities (sequential endpoint wiring)

**Within Phase 5 (US3 - Update)**:
- T050 and T051 can run in parallel (different endpoints, same file)

**Within Phase 6 (US4 - Delete)**:
- No parallel opportunities (sequential endpoint wiring)

**Within Phase 7 (US5 - Mark Status)**:
- T070-T072 can run in parallel (testing/verification tasks)

**Within Phase 8 (US6 - Retrieve)**:
- No parallel opportunities (sequential endpoint wiring)

**Within Phase 9 (Polish)**:
- T090 and T096 can run in parallel (different parts of main.py)
- T091-T094 can run in parallel (different middleware/handlers)

### Execution Graph

```
Phase 1 (T001-T006) ─────┐
                         │
Phase 2 (T007-T022) ──────┼──► Phases 3-8 (US1-US6) ──► Phase 9 (Polish)
                         │          │                       │
                         │          └──► All can run ◄──────┘
                         │          after Phase 2
```

---

## Implementation Strategy

### Sequential (Single Agent)

1. Complete Phase 1: Setup (T001-T006)
2. Complete Phase 2: Foundational (T007-T022)
3. Complete Phase 3: Create Todo (T030-T033)
4. **STOP and VALIDATE**: Test create functionality with curl
5. Complete Phase 4: List Todos (T040-T043)
6. **STOP and VALIDATE**: Test list functionality
7. Complete Phase 5: Update Todo (T050-T056)
8. **STOP and VALIDATE**: Test update functionality
9. Complete Phase 6: Delete Todo (T060-T064)
10. **STOP and VALIDATE**: Test delete functionality
11. Complete Phase 7: Mark Status (T070-T073)
12. **STOP and VALIDATE**: Test status change functionality
13. Complete Phase 8: Retrieve Single (T080-T084)
14. **STOP and VALIDATE**: Test single retrieve functionality
15. Complete Phase 9: Polish (T090-T096)
16. **FINAL VALIDATION**: Test all endpoints, verify CORS, check docs at /docs

### Parallel (Multiple Agents)

With multiple agents:
1. Team completes Phase 1 + Phase 2 together
2. Once Foundational is done:
   - Agent A: Phase 3 (Create Todo)
   - Agent B: Phase 4 (List Todos)
   - Agent C: Phase 6 (Delete Todo) - depends on nothing
   - Agent D: Phase 8 (Retrieve Single) - depends on nothing
3. Once Create + List done:
   - Agent A: Phase 5 (Update Todo) - builds on endpoints
   - Agent B: Phase 7 (Mark Status) - uses Update endpoints
4. Once Phases 3-8 done:
   - Team: Phase 9 (Polish)

---

## Reference Documents

| Document | Path | Purpose |
|----------|------|---------|
| Specification | `specs/001-fastapi-rest-api/spec.md` | User stories, acceptance criteria, error messages |
| Implementation Plan | `specs/001-fastapi-rest-api/plan.md` | Architecture, module structure, decisions |
| Data Model | `specs/001-fastapi-rest-api/data-model.md` | Task entity, repository interface, validation |
| Research | `specs/001-fastapi-rest-api/research.md` | Technology decisions and rationale |
| Quickstart | `specs/001-fastapi-rest-api/quickstart.md` | Usage examples for validation |
| OpenAPI Contract | `specs/001-fastapi-rest-api/contracts/openapi.json` | API endpoint specifications |
| Constitution | `.specify/memory/constitution.md` | Governing principles |

---

## Notes

- **[P]** tasks = different files, no dependencies between them
- **[Story]** label maps task to specific phase for traceability
- Each user story should be independently completable and testable
- User Story 7 (Mark Status) reuses PUT/PATCH endpoints from User Story 3
- Commit after each task or logical group
- Stop at each checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All Phase II code MUST reside in src/phase2/ directory (no Phase I modifications)
- Tests are optional per spec; manual API testing expected

## MVP Scope

**Minimum Viable Product** (first release candidate):
- Phase 1: Setup
- Phase 2: Foundational
- Phase 3: User Story 1 (Create Todo)
- Phase 4: User Story 2 (List Todos)
- Phase 9: Polish

This MVP provides basic CRUD (Create + Read) functionality and validates core architecture.
