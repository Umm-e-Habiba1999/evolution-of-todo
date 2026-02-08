---
id: "008"
title: "Fix Priority Parameter Error"
stage: "green"
date_iso: "2026-02-06"
surface: "agent"
model: "claude-opus-4-6"
feature: "none"
branch: "001-fastapi-rest-api"
user: "user"
command: "Fix TypeError: TaskRepository.add() got unexpected keyword argument 'priority'"
labels: ["api", "backend", "database", "model", "repository", "schema"]
---

# Fix Priority Parameter Error

## User Input
Frontend and backend run, but adding a task gives "Network Error". Backend logs show: TypeError: TaskRepository.add() got an unexpected keyword argument 'priority'. Frontend API calls may be sending extra fields like 'priority' that backend doesn't expect.

## Response Summary
Fixed the TypeError by updating the TaskRepository and related models to accept and handle the 'priority' parameter. Added priority field to Todo model, repository methods, and response schemas.

## Files Modified
- E:\hackahton2\evolution-of-todo\src\phase2\models\todo.py
- E:\hackahton2\evolution-of-todo\src\phase2\repository\todo_repository.py
- E:\hackahton2\evolution-of-todo\src\phase2\models\schemas.py
- E:\hackahton2\evolution-of-todo\src\phase2\routes\todos.py
- E:\hackahton2\evolution-of-todo\frontend\src\app\page.tsx

## Technical Details
- Added 'priority' field to Todo model with default value "Medium"
- Updated TaskRepository.add() method to accept 'priority' parameter
- Updated TaskRepository.update() method to accept 'priority' parameter
- Updated TaskResponse schema to include 'priority' field
- Updated all route handlers to include priority in response objects
- Updated frontend TypeScript interface to handle priority field

## Outcome
- POST /api/tasks now works without 500 Internal Server Error
- No more "Network Error" in browser
- JWT authentication remains intact
- All functionality (login, register, get tasks) continues to work
- Database schema updated to include priority field