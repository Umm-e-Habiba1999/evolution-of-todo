
# Implementation Plan: Phase I - In-Memory Todo List

**Branch**: `phase-i` | **Date**: 2025-12-28 | **Spec**: `specs/phase-i/spec.md`
**Input**: Feature specification from `/specs/phase-i/spec.md`

## Summary

Phase I delivers a single-file Python console application providing in-memory todo list management for a single user. The application stores tasks in a Python list during the session and provides a menu-driven CLI interface for CRUD operations. No persistence, databases, files, or web concepts are used. The architecture separates data handling (Task class, TaskRepository) from CLI interaction (Menu class, main loop) for clean separation of concerns.

## Technical Context

**Language/Version**: Python 3.10+ (standard library only, no external dependencies)
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory Python list (session-scoped)
**Testing**: pytest for unit tests (optional per spec)
**Target Platform**: Cross-platform CLI (Windows, macOS, Linux)
**Project Type**: Single project (single Python file at repository root)
**Performance Goals**: Task operations complete within 1 second; app startup within 2 seconds
**Constraints**: No databases, no file I/O, no web/API concepts, no external dependencies
**Scale/Scope**: Single user, single session, 10-100 tasks expected

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-Driven Development (MANDATORY) | ✅ PASS | Following spec-first workflow |
| II. Agent Behavior Rules | ✅ PASS | No feature invention; implementation matches spec |
| III. Phase Governance | ✅ PASS | Strict Phase I scope; no future-phase features |
| IV. Technology Constraints | ✅ PASS | Python, no DB/files/web, in-memory only |
| V. Quality Principles | ✅ PASS | Clean architecture with separation of concerns |

**Result**: All gates PASS - proceeding with implementation planning.

## Project Structure

### Documentation (this feature)

```text
specs/phase-i/
├── plan.md              # This file (/sp.plan command output)
├── spec.md              # Feature specification (/sp.specify command output)
├── data-model.md        # Entity definitions and validation rules
└── quickstart.md        # Running the application
```

### Source Code (repository root)

```text
.
├── todo.py              # Main application entry point
├── task.py              # Task class (data model)
├── repository.py        # TaskRepository (in-memory storage)
├── cli.py               # Menu and CLI interaction
├── errors.py            # Custom exceptions
└── tests/               # Optional test directory
    └── unit/
        └── test_task.py
```

**Structure Decision**: Single project with clean separation:
- `todo.py`: Main entry point and menu loop
- `task.py`: Task dataclass/model
- `repository.py`: In-memory task storage with ID generation
- `cli.py`: Console input/output handling
- `errors.py`: Domain-specific exceptions

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No complexity violations detected. This implementation uses the simplest viable approach for Phase I.

## Architecture

### Component Diagram

```
┌─────────────────────────────────────┐
│           todo.py                   │
│   (main loop, menu control)         │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│            cli.py                   │
│   (user input, output display)      │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│         repository.py               │
│     (in-memory task storage)        │
│   - ID generation                   │
│   - CRUD operations                 │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│           task.py                   │
│      (Task data model)              │
│   - id, description, completed      │
└─────────────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│          errors.py                  │
│      (custom exceptions)            │
└─────────────────────────────────────┘
```

### Data Flow

1. User selects menu option in `todo.py`
2. `cli.py` handles input validation and prompt display
3. `repository.py` performs CRUD on `tasks` list
4. `task.py` provides Task data structure
5. Results displayed via `cli.py` back to user

## Technical Decisions

### 1. In-Memory Storage

**Decision**: Python list for task storage

**Rationale**:
- Simplest data structure for sequential ID assignment
- No external dependencies required
- Sufficient for Phase I scope (single user, session-scoped)

**Alternatives Considered**:
- Dictionary: Would add complexity without benefit for sequential IDs
- Set: Cannot preserve insertion order in older Python versions

### 2. ID Generation Strategy

**Decision**: Integer counter starting at 1, incrementing per task

**Rationale**:
- Simple and predictable
- Matches spec requirement for sequential IDs
- No collisions possible during session

**Implementation**: `next_id = max([t.id for t in tasks], default=0) + 1`

### 3. Task Representation

**Decision**: Python dataclass with field validation

**Rationale**:
- Type hints provide documentation
- Dataclass provides equality, repr automatically
- Validation in `__post_init__` or factory function

### 4. CLI Control Flow

**Decision**: Infinite menu loop with input validation

**Rationale**:
- Simple while loop matches user expectations
- Clear 1-7 menu options per spec
- Input validation at each step

### 5. Separation of Concerns

**Decision**: Separate modules for CLI, data, and orchestration

**Rationale**:
- Follows Quality Principles from constitution
- Enables independent testing of each layer
- Clear boundaries simplify future refactoring

## Error Handling Strategy

### Exception Hierarchy

```
TodoError (base)
├── ValidationError
│   ├── EmptyInputError
│   └── InvalidIdFormatError
└── NotFoundError
```

### Error Cases

| Scenario | Handling |
|----------|----------|
| Empty description | ValidationError raised, caught by CLI, displayed as error |
| Non-existent task ID | NotFoundError raised, caught by CLI, displayed as error |
| Invalid ID format (non-numeric) | InvalidIdFormatError raised, caught by CLI |
| Empty menu selection | ValidationError raised, caught by CLI |

## Quickstart

```bash
# Run the application
python todo.py

# Expected output:
# === TODO LIST ===
# 1. Add Task
# 2. View Tasks
# ...
# Enter your choice (1-7):
```

## Next Steps

After this plan is approved:
1. Run `/sp.tasks` to generate implementation tasks
2. Execute tasks via `/sp.implement`
3. Verify against Phase I specification acceptance criteria
