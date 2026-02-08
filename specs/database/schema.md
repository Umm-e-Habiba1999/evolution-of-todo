# Database Schema Specification

**Feature Branch**: `001-fastapi-rest-api`
**Created**: 2026-01-05
**Status**: Active
**Part of**: Phase II - FastAPI REST API

## Overview

This document defines the data models used by the Phase II API. Since Phase II uses in-memory storage, this schema represents the Python dataclass structures, not a relational database schema.

## Entities

### User

Represents an authenticated user of the system.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | Integer | Primary Key, Auto-increment | Unique user identifier |
| username | String | Unique, 3-50 chars, alphanumeric | User's login name |
| email | String | Unique, valid email format | User's email address |
| password_hash | String | bcrypt hash (60 chars) | Hashed password (never exposed) |
| created_at | DateTime | Auto-generated | Account creation timestamp |

**Python Model**:
```python
@dataclass
class User:
    id: int
    username: str
    email: str
    password_hash: str
    created_at: datetime
```

### Task

Represents a todo task belonging to a user.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | Integer | Auto-increment per user | Unique task identifier per user |
| user_id | Integer | Foreign Key (User.id) | Owner of the task |
| title | String | 1-100 chars | Task title |
| description | String | 1-280 chars | Task details |
| status | Enum | "complete" or "incomplete" | Task completion status |
| created_at | DateTime | Auto-generated | Task creation timestamp |
| updated_at | DateTime | Auto-updated | Last modification timestamp |

**Python Model**:
```python
@dataclass
class Task:
    id: int
    user_id: int
    title: str
    description: str
    status: str  # "complete" or "incomplete"
    created_at: datetime
    updated_at: datetime
```

## Relationships

```
User (1) ───< (n) Task
```

- One user can have many tasks
- Each task belongs to exactly one user
- Cascade delete: Deleting a user deletes all their tasks

## Indexes (for future database implementation)

- User.username (unique)
- User.email (unique)
- Task(user_id, id) - composite for user-specific queries
- Task.status - for filtering by status

## In-Memory Storage

Since Phase II uses in-memory storage:

```python
# User storage
users: List[User] = []

# Task storage (indexed by user_id for isolation)
tasks_by_user: Dict[int, List[Task]] = {}
```

## Validation Rules

### Username
- Minimum 3 characters
- Maximum 50 characters
- Alphanumeric only (a-z, A-Z, 0-9)
- Unique across all users

### Email
- Valid email format (RFC 5322)
- Unique across all users

### Password
- Minimum 6 characters
- Stored as bcrypt hash (60 characters)

### Title
- Minimum 1 character
- Maximum 100 characters
- Required

### Description
- Minimum 1 character
- Maximum 280 characters
- Required

### Status
- Must be either "complete" or "incomplete"
- Defaults to "incomplete"
