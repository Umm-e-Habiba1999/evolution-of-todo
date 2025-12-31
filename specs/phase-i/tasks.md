# Tasks: Phase I - In-Memory Todo List

**Input**: Design documents from `/specs/phase-i/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, quickstart.md

**Tests**: Tests are NOT required by Phase I specification. Only manual testing via CLI.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., SETUP, MODEL, US1, etc.)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and module structure

- [ ] T001 Create errors.py with custom exception hierarchy (TodoError, ValidationError, EmptyInputError, InvalidIdFormatError, NotFoundError)
- [ ] T002 Create task.py with Task dataclass including id, description, completed fields and __post_init__ validation

**Checkpoint**: Foundation modules created - data layer ready

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: In-memory storage that all user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T003 [P] [MODEL] Implement TaskRepository in repository.py with add(), get_all(), get_by_id() methods
- [ ] T004 [P] [MODEL] Extend TaskRepository with update(), delete() methods for CRUD operations
- [ ] T005 [P] [MODEL] Extend TaskRepository with mark_complete() and mark_incomplete() methods
- [ ] T006 [P] [MODEL] Implement ID generation strategy (sequential integer starting at 1) in repository.py

**Checkpoint**: Repository ready - all user story implementations can now begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1)

**Goal**: User can add new tasks with descriptions to the todo list

**Independent Test**: Launch app, select "Add Task", enter description, verify task appears in list with correct ID

### Implementation for User Story 1

- [ ] T010 [US1] Implement get_description_input() in cli.py for safe user input with validation
- [ ] T011 [US1] Implement add_task_flow() in cli.py to handle add task user interaction
- [ ] T012 [US1] Connect Add Task menu option to repository.add() in todo.py
- [ ] T013 [US1] Add success message formatting "Task added successfully! (ID: {id})" in cli.py

**Checkpoint**: User Story 1 complete - tasks can be added

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: User can see all current tasks with their status

**Independent Test**: Add multiple tasks, select "View Tasks", verify all appear with correct formatting

### Implementation for User Story 2

- [ ] T020 [US2] Implement format_task() in cli.py for displaying single task with [ ]/[X] status indicator
- [ ] T021 [US2] Implement format_task_list() in cli.py for displaying all tasks with truncation (>50 chars)
- [ ] T022 [US2] Implement display_tasks() in cli.py with empty list message handling
- [ ] T023 [US2] Connect View Tasks menu option to repository.get_all() in todo.py

**Checkpoint**: User Story 2 complete - tasks can be viewed

---

## Phase 5: User Story 3 - Update Task (Priority: P1)

**Goal**: User can modify existing task descriptions

**Independent Test**: Add task, update description, verify change appears correctly

### Implementation for User Story 5

- [ ] T030 [US3] Implement get_task_id_input() in cli.py for validated ID input with error handling
- [ ] T031 [US3] Implement update_task_flow() in cli.py to handle update task user interaction
- [ ] T032 [US3] Connect Update Task menu option to repository.update() in todo.py
- [ ] T033 [US3] Add error handling for non-existent ID: "Error: No task found with ID {id}."
- [ ] T034 [US3] Add error handling for empty description on update

**Checkpoint**: User Story 3 complete - task descriptions can be modified

---

## Phase 6: User Story 4 - Delete Task (Priority: P1)

**Goal**: User can remove tasks from the list

**Independent Test**: Add multiple tasks, delete one, verify it's removed and others remain

### Implementation for User Story 4

- [ ] T040 [US4] Reuse get_task_id_input() from T030 for delete flow
- [ ] T041 [US4] Implement delete_task_flow() in cli.py to handle delete task user interaction
- [ ] T042 [US4] Connect Delete Task menu option to repository.delete() in todo.py
- [ ] T043 [US4] Add success message "Task deleted successfully!" in cli.py
- [ ] T044 [US4] Add error handling for non-existent ID on delete

**Checkpoint**: User Story 4 complete - tasks can be deleted

---

## Phase 7: User Story 5 - Mark Complete/Incomplete (Priority: P1)

**Goal**: User can toggle task completion status

**Independent Test**: Add task, mark complete, verify [X], mark incomplete, verify [ ]

### Implementation for User Story 5

- [ ] T050 [US5] Reuse get_task_id_input() from T030 for status change flows
- [ ] T051 [US5] Implement mark_complete_flow() in cli.py for marking tasks complete
- [ ] T052 [US5] Implement mark_incomplete_flow() in cli.py for marking tasks incomplete
- [ ] T053 [US5] Connect Mark Complete menu option to repository.mark_complete() in todo.py
- [ ] T054 [US5] Connect Mark Incomplete menu option to repository.mark_incomplete() in todo.py
- [ ] T055 [US5] Add success messages "Task marked as complete!" and "Task marked as incomplete!"
- [ ] T056 [US5] Add error handling for non-existent ID on status changes

**Checkpoint**: User Story 5 complete - task status can be toggled

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Menu system, startup, exit flow, and integration

- [ ] T060 [MENU] Implement display_menu() in cli.py showing all 7 options (Add, View, Update, Delete, Mark Complete, Mark Incomplete, Exit)
- [ ] T061 [MENU] Implement get_menu_choice() in cli.py with validation for 1-7 range
- [ ] T062 [MENU] Implement display_welcome() in cli.py with application title
- [ ] T063 [MENU] Implement display_goodbye() in cli.py with exit message
- [ ] T064 [APP] Create main() function in todo.py with infinite menu loop
- [ ] T065 [APP] Wire all menu options to corresponding CLI flow functions in todo.py
- [ ] T066 [APP] Add application exit condition (choice == 7) in todo.py

**Checkpoint**: All phases complete - application fully functional

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|------------|--------|
| Phase 1: Setup | None | Phase 2 |
| Phase 2: Foundational | Phase 1 | Phases 3-7 |
| Phase 3: Add Task | Phase 2 | Phase 8 |
| Phase 4: View Tasks | Phase 2 | Phase 8 |
| Phase 5: Update Task | Phase 2 | Phase 8 |
| Phase 6: Delete Task | Phase 2 | Phase 8 |
| Phase 7: Mark Status | Phase 2 | Phase 8 |
| Phase 8: Polish | Phases 3-7 | Done |

### Parallel Opportunities

- T001 and T002 can run in parallel
- T003, T004, T005, T006 can run in parallel (all in repository.py)
- T010, T020, T030, T040, T050 can run in parallel (all CLI flow implementations)
- T011 depends on T010; T012 depends on T011 (sequential within US1)
- T021 depends on T020; T022 depends on T020; T023 depends on T021, T022 (sequential within US2)
- T031 depends on T030; T032 depends on T031 (sequential within US3)
- T041 depends on T030; T042 depends on T041 (sequential within US4)
- T051 depends on T030; T052 depends on T030; T053 depends on T051; T054 depends on T052 (within US5)
- T060-T063 can run in parallel (all CLI display functions)
- T064-T066 depend on T060-T063

### Execution Graph

```
Phase 1 (T001, T002) ─────┐
                           │
Phase 2 (T003-T006) ──────┼──► Phases 3-7 (US1-US5) ──► Phase 8 (Polish)
                           │          │                       │
                           │          └──► All can run ◄──────┘
                           │          after Phase 2
```

---

## Implementation Strategy

### Sequential (Single Agent)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: Add Task
4. **STOP and VALIDATE**: Test add functionality
5. Complete Phase 4: View Tasks
6. **STOP and VALIDATE**: Test view functionality
7. Complete Phase 5: Update Task
8. **STOP and VALIDATE**: Test update functionality
9. Complete Phase 6: Delete Task
10. **STOP and VALIDATE**: Test delete functionality
11. Complete Phase 7: Mark Status
12. **STOP and VALIDATE**: Test status changes
13. Complete Phase 8: Polish
14. **FINAL VALIDATION**: Run quickstart.md scenarios

### Parallel (Multiple Agents)

With multiple agents:
1. Team completes Phase 1 + Phase 2 together
2. Once Foundational is done:
   - Agent A: Phase 3 (Add Task)
   - Agent B: Phase 4 (View Tasks)
   - Agent C: Phase 5 (Update Task)
3. Once Add + View done:
   - Agent A: Phase 6 (Delete Task)
   - Agent B: Phase 7 (Mark Status)
4. Once Phases 3-7 done:
   - Agent A: Phase 8 (Polish)

---

## Reference Documents

| Document | Path | Purpose |
|----------|------|---------|
| Specification | `specs/phase-i/spec.md` | User stories, acceptance criteria, error messages |
| Implementation Plan | `specs/phase-i/plan.md` | Architecture, module structure, decisions |
| Data Model | `specs/phase-i/data-model.md` | Task entity, repository interface, validation |
| Quickstart | `specs/phase-i/quickstart.md` | Usage examples for validation |
| Constitution | `.specify/memory/constitution.md` | Governing principles |

---

## Notes

- **[P]** tasks = different files, no dependencies between them
- **[Story]** label maps task to specific phase for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at each checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
