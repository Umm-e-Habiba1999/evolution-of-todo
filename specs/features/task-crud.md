# Feature Specification: Task CRUD Operations

**Feature Branch**: `001-fastapi-rest-api`
**Created**: 2026-01-05
**Status**: Active
**Part of**: Phase II - FastAPI REST API

## Overview

This document defines the CRUD (Create, Read, Update, Delete) operations for tasks within the authenticated user's scope. All operations require JWT authentication and enforce user data isolation.

## User Scenarios

### Create Task

As an authenticated user, I want to create a new task so that I can track my todos.

**Acceptance Criteria**:
- Task is associated with authenticated user
- Title and description are required
- Status defaults to "incomplete"
- Returns HTTP 201 with created task

### Read Tasks (List)

As an authenticated user, I want to view all my tasks so that I can see what I need to do.

**Acceptance Criteria**:
- Only returns tasks belonging to authenticated user
- Returns empty list if no tasks exist
- Returns HTTP 200 with array of tasks

### Read Task (Single)

As an authenticated user, I want to view a specific task so that I can see its details.

**Acceptance Criteria**:
- Only returns task if it belongs to authenticated user
- Returns HTTP 404 if task not found or belongs to another user
- Returns HTTP 200 with task object

### Update Task (Full)

As an authenticated user, I want to fully update a task so that I can replace all its fields.

**Acceptance Criteria**:
- Only updates task if it belongs to authenticated user
- All fields (title, description, status) are required
- Returns HTTP 200 with updated task
- Returns HTTP 404 if task not found or belongs to another user

### Update Task (Partial)

As an authenticated user, I want to partially update a task so that I can change just some fields.

**Acceptance Criteria**:
- Only updates task if it belongs to authenticated user
- Only provided fields are updated
- Returns HTTP 200 with updated task
- Returns HTTP 404 if task not found or belongs to another user

### Delete Task

As an authenticated user, I want to delete a task so that I can remove completed or unwanted tasks.

**Acceptance Criteria**:
- Only deletes task if it belongs to authenticated user
- Returns HTTP 204 on success
- Returns HTTP 404 if task not found or belongs to another user

### Mark Complete

As an authenticated user, I want to mark a task as complete so that I can track my progress.

**Acceptance Criteria**:
- Only updates task if it belongs to authenticated user
- Status changes to "complete"
- Returns HTTP 200 with updated task
- Returns HTTP 404 if task not found or belongs to another user

### Mark Incomplete

As an authenticated user, I want to mark a task as incomplete so that I can reopen completed tasks.

**Acceptance Criteria**:
- Only updates task if it belongs to authenticated user
- Status changes to "incomplete"
- Returns HTTP 200 with updated task
- Returns HTTP 404 if task not found or belongs to another user

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/{user_id}/tasks` | Create a new task |
| GET | `/api/{user_id}/tasks` | List all tasks for user |
| GET | `/api/{user_id}/tasks/{task_id}` | Get single task |
| PUT | `/api/{user_id}/tasks/{task_id}` | Replace task |
| PATCH | `/api/{user_id}/tasks/{task_id}` | Partial update task |
| DELETE | `/api/{user_id}/tasks/{task_id}` | Delete task |
| PATCH | `/api/{user_id}/tasks/{task_id}/complete` | Mark task complete |
| PATCH | `/api/{user_id}/tasks/{task_id}/incomplete` | Mark task incomplete |

## Data Model

See [Database Schema](../database/schema.md) for detailed data model.

## Authentication Requirements

- All endpoints require valid JWT Bearer token
- Token must be in `Authorization` header: `Bearer <token>`
- Token user_id must match `{user_id}` in URL path
- Invalid/missing token returns HTTP 401
