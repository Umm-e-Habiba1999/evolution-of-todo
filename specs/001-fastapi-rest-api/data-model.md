# Data Model: Phase II - FastAPI REST API

**Date**: 2026-01-01
**Feature**: 001-fastapi-rest-api

## Overview

This document defines the data model for Phase II, including entities, attributes, validation rules, and state transitions. All entities are stored in-memory with no persistence beyond session lifetime.

## Entity: Todo

### Description

Represents a single todo item in the todo list. Each todo has a unique identifier within the server session, a title and description for content, and a completion status.

### Attributes

| Field | Type | Constraints | Default | Description |
|-------|------|-------------|---------|-------------|
| `id` | `int` | unique, positive, sequential, auto-assigned | N/A | Unique identifier within server session |
| `title` | `str` | 1-100 characters, required, non-empty | N/A | Main label or name of the todo |
| `description` | `str` | 1-280 characters, required, non-empty | N/A | Detailed information about the todo |
| `status` | `Literal["complete", "incomplete"]` | required, enum | `"incomplete"` | Current completion state |

### Validation Rules

1. **ID Generation**:
   - Automatically assigned when todo is created
   - Starts at 1 for first todo
   - Increments by 1 for each new todo
   - Sequential and unique within server session
   - Never reused after deletion (holes allowed in sequence)

2. **Title Validation**:
   - Must be non-empty string (length >= 1)
   - Maximum length: 100 characters
   - Cannot be None or null
   - Trimmed whitespace considered (space-only strings fail validation)

3. **Description Validation**:
   - Must be non-empty string (length >= 1)
   - Maximum length: 280 characters
   - Cannot be None or null
   - Trimmed whitespace considered (space-only strings fail validation)

4. **Status Validation**:
   - Must be exactly `"complete"` or `"incomplete"`
   - Case-sensitive
   - Defaults to `"incomplete"` when todo is created
   - Cannot be None or null

### State Transitions

```
    ┌─────────────────────┐
    │                     │
    ▼                     │
┌──────────┐              │
│incomplete│───────────────┤
└──────────┘              │
    │                     │
    │mark_complete()       │
    ▼                     │
┌──────────┐              │
│ complete │───────────────┤
└──────────┘              │
    │                     │
    │mark_incomplete()     │
    ▼                     │
    │                     │
    └─────────────────────┘
```

**Transitions**:
- `incomplete` → `complete`: Triggered by PATCH/PUT with status="complete"
- `complete` → `incomplete`: Triggered by PATCH/PUT with status="incomplete"
- Both transitions are reversible and idempotent

### Invariants

1. **ID Invariant**: Every todo has a unique, positive integer ID
2. **Title Invariant**: Every todo has a non-empty title (1-100 chars)
3. **Description Invariant**: Every todo has a non-empty description (1-280 chars)
4. **Status Invariant**: Every todo has a valid status (complete or incomplete)

### Relationships

No relationships in Phase II (single todo list, no nested entities).

## Pydantic Schemas

### Request Schemas

#### TodoCreate

Used for creating new todos (POST /api/todos).

```python
class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=280)
```

**Validation**:
- `title`: Required, 1-100 characters
- `description`: Required, 1-280 characters
- Status not included (defaults to "incomplete")

#### TodoUpdate

Used for partially updating todos (PATCH /api/todos/{todo_id}).

```python
from pydantic import BaseModel, Field
from typing import Optional
from pydantic import Literal

class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, min_length=1, max_length=280)
    status: Optional[Literal["complete", "incomplete"]] = None
```

**Validation**:
- All fields optional
- Only provided fields validated
- At least one field must be provided (handled in business logic)
- `title`: 1-100 characters if provided
- `description`: 1-280 characters if provided
- `status`: Must be "complete" or "incomplete" if provided

#### TodoReplace

Used for replacing entire todos (PUT /api/todos/{todo_id}).

```python
from pydantic import BaseModel, Field, Literal

class TodoReplace(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=280)
    status: Literal["complete", "incomplete"]
```

**Validation**:
- All fields required
- `title`: Required, 1-100 characters
- `description`: Required, 1-280 characters
- `status`: Required, must be "complete" or "incomplete"

### Response Schemas

#### TodoResponse

Used for returning todos in all responses (GET, POST, PUT, PATCH).

```python
from pydantic import BaseModel, Literal

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    status: Literal["complete", "incomplete"]

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "title": "Buy groceries",
                "description": "Get milk and eggs",
                "status": "incomplete"
            }
        }
    )
```

**Validation**:
- `id`: Positive integer (from repository)
- `title`: 1-100 characters (from database model)
- `description`: 1-280 characters (from database model)
- `status`: "complete" or "incomplete" (from database model)

## In-Memory Storage Structure

### Python List Implementation

```python
# Repository internal structure
tasks: List[Todo] = []

# Each Todo object
class Todo:
    def __init__(self, id: int, title: str, description: str, status: str):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
```

### ID Generation Logic

```python
def get_next_id(tasks: List[Todo]) -> int:
    """Generate next sequential ID."""
    if not tasks:
        return 1
    return max(t.id for t in tasks) + 1
```

**Behavior**:
- First todo gets ID 1
- Second todo gets ID 2, etc.
- Deleting todos does not reuse IDs
- Empty repository resets to ID 1 on server restart

## Data Integrity Constraints

### Session-Scoped Lifetime

- All todos exist only during server session
- Server restart clears all data (no persistence)
- No transaction or rollback support (not needed for in-memory)

### Concurrent Access

- Phase II assumes single client or sequential requests
- No locking mechanisms required (FastAPI async handles concurrency)
- Race conditions possible with simultaneous requests (acceptable for Phase II scope)

## Example Data

### Example Todo (Incomplete)

```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Get milk, eggs, and bread from the store",
  "status": "incomplete"
}
```

### Example Todo (Complete)

```json
{
  "id": 2,
  "title": "Call dentist",
  "description": "Schedule appointment for teeth cleaning",
  "status": "complete"
}
```

## Validation Error Messages

### Title Errors

| Scenario | Error Message |
|----------|---------------|
| Empty title | "Title cannot be empty" |
| Title too long (>100 chars) | "Title must be at most 100 characters" |
| Title missing | "Title field is required" |

### Description Errors

| Scenario | Error Message |
|----------|---------------|
| Empty description | "Description cannot be empty" |
| Description too long (>280 chars) | "Description must be at most 280 characters" |
| Description missing | "Description field is required" |

### Status Errors

| Scenario | Error Message |
|----------|---------------|
| Invalid status value | "Status must be 'complete' or 'incomplete'" |

### ID Errors

| Scenario | Error Message |
|----------|---------------|
| Non-existent ID | "Todo with ID {id} not found" |
| Invalid ID format (non-numeric) | "ID must be a valid integer" |

## Future Considerations

### Phase III+ (Not in Phase II Scope)

The following may be added in future phases:
- Multiple todo lists (categorization)
- Priority levels
- Due dates
- Tags/labels
- Nested todos or subtasks
- User ownership and multiple users

These are NOT part of Phase II and MUST NOT be implemented.

## Compliance

This data model complies with:
- Phase II specification requirements
- Constitution Phase Governance (strict Phase II scope)
- Quality Principles (clean separation, testability)
- Technology Constraints (in-memory only, no databases)
