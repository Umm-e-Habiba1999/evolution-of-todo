# Feature Specification: Phase I - In-Memory Todo List

**Feature Branch**: `phase-i`
**Created**: 2025-12-28
**Status**: Draft
**Input**: User description for Phase I in-memory todo list application

## Overview

Phase I delivers a basic in-memory Python console application for a single user to manage a todo list. The application operates entirely in memory with no persistence beyond runtime. This specification strictly defines WHAT Phase I must deliver, with no references to future phases or features.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add Task (Priority: P1)

As a user, I want to add new tasks to my todo list so that I can track what I need to do.

**Why this priority**: Adding tasks is the fundamental capability without which the todo list has no purpose.

**Independent Test**: Can be tested by launching the application, selecting "Add Task", entering task details, and verifying the task appears in the list with correct data.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** the user selects "Add Task" and enters a valid task description, **Then** the task is added to the in-memory list and assigned a unique ID.

2. **Given** the application is running, **When** the user selects "Add Task" and enters an empty description, **Then** the system displays an error message and does not add the task.

3. **Given** the application has existing tasks, **When** the user adds a new task, **Then** all existing tasks remain unchanged and the new task receives the next sequential ID.

---

### User Story 2 - View Task List (Priority: P1)

As a user, I want to see all my current tasks so that I can review what needs to be done.

**Why this priority**: Viewing tasks is essential for the core use case of tracking todo items.

**Independent Test**: Can be tested by launching the application, adding multiple tasks, selecting "View Tasks", and verifying all added tasks appear with correct formatting.

**Acceptance Scenarios**:

1. **Given** the application is running with no tasks, **When** the user selects "View Tasks", **Then** the system displays a message indicating the task list is empty.

2. **Given** the application has one or more tasks, **When** the user selects "View Tasks", **Then** all tasks are displayed with their ID, description, and completion status.

3. **Given** the application has tasks with varying completion statuses, **When** the user selects "View Tasks", **Then** each task clearly shows whether it is complete or incomplete.

---

### User Story 3 - Update Task (Priority: P1)

As a user, I want to update existing task descriptions so that I can correct mistakes or refine my task details.

**Why this priority**: Users need the ability to modify tasks after creation to maintain accurate task tracking.

**Independent Test**: Can be tested by adding a task, viewing it, updating its description, and verifying the updated description appears correctly.

**Acceptance Scenarios**:

1. **Given** the application has at least one task, **When** the user selects "Update Task" and enters a valid task ID and new description, **Then** the task's description is updated and the task remains in its current completion state.

2. **Given** the application has tasks, **When** the user selects "Update Task" and enters a non-existent ID, **Then** the system displays an error message and no tasks are modified.

3. **Given** the application has at least one task, **When** the user selects "Update Task" and enters an empty new description, **Then** the system displays an error message and the task description remains unchanged.

---

### User Story 4 - Delete Task (Priority: P1)

As a user, I want to remove tasks from my list so that I can eliminate completed or unwanted tasks.

**Why this priority**: Task deletion maintains list relevance and prevents clutter from obsolete items.

**Independent Test**: Can be tested by adding multiple tasks, deleting one, and verifying it no longer appears in the list while others remain.

**Acceptance Scenarios**:

1. **Given** the application has at least one task, **When** the user selects "Delete Task" and enters a valid task ID, **Then** the task is removed from the in-memory list.

2. **Given** the application has multiple tasks, **When** the user deletes one task, **Then** all other tasks remain unchanged with their original IDs.

3. **Given** the application has tasks, **When** the user selects "Delete Task" and enters a non-existent ID, **Then** the system displays an error message and no tasks are deleted.

---

### User Story 5 - Mark Task Complete/Incomplete (Priority: P1)

As a user, I want to mark tasks as complete or incomplete so that I can track my progress.

**Why this priority**: Status tracking is essential for todo list functionality, allowing users to distinguish between pending and finished work.

**Independent Test**: Can be tested by adding a task, marking it complete, verifying it shows as complete, then marking it incomplete and verifying the status change.

**Acceptance Scenarios**:

1. **Given** the application has at least one incomplete task, **When** the user selects "Mark Complete" and enters a valid task ID, **Then** the task's status changes to complete.

2. **Given** the application has at least one complete task, **When** the user selects "Mark Incomplete" and enters a valid task ID, **Then** the task's status changes to incomplete.

3. **Given** the application has tasks, **When** the user attempts to mark a non-existent ID as complete or incomplete, **Then** the system displays an error message and no task statuses are modified.

---

### Edge Cases

- **Empty input**: When the user presses Enter without entering a description or ID, the system MUST prompt for valid input and display an appropriate error message.

- **Invalid ID format**: When the user enters a non-numeric ID, the system MUST display an error message and reject the input.

- **ID out of range**: When the user enters a valid numeric format but no task exists with that ID, the system MUST display an error message.

- **Application exit**: When the user selects exit, the application MUST terminate cleanly without any cleanup errors (since no persistence exists).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST provide a console-based menu interface with options for Add, View, Update, Delete, Mark Complete, Mark Incomplete, and Exit.

- **FR-002**: The system MUST store all tasks in memory using a Python data structure for the duration of a single application session.

- **FR-003**: The system MUST assign each task a unique integer ID starting at 1 and incrementing by 1 for each new task.

- **FR-004**: The system MUST allow users to add tasks with a non-empty description string (minimum 1 character, maximum 280 characters).

- **FR-005**: The system MUST display all tasks showing ID, description (truncated if >50 characters), and completion status.

- **FR-006**: The system MUST allow users to update only the description of existing tasks by providing the task ID.

- **FR-007**: The system MUST allow users to delete tasks by providing the task ID.

- **FR-008**: The system MUST allow users to mark tasks as complete or incomplete by providing the task ID.

- **FR-009**: The system MUST validate all user inputs and display clear error messages for invalid inputs.

- **FR-010**: The system MUST display a clear welcome message and main menu upon application startup.

### Key Entities

- **Task**: Represents a single todo item with the following attributes:
  - `id`: Integer, unique within the session, auto-incremented
  - `description`: String, 1-280 characters, non-empty
  - `completed`: Boolean, defaults to False when created

### Data Model Constraints

| Field | Type | Constraints | Default |
|-------|------|-------------|---------|
| id | integer | unique, positive, sequential | auto-assigned |
| description | string | 1-280 chars, required | N/A |
| completed | boolean | required | false |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully add a task on the first attempt with valid input (target: 100% success rate for valid inputs).

- **SC-002**: Users can view all tasks in a single view without pagination or scrolling requirements.

- **SC-003**: Task operations (add, view, update, delete, status change) complete within 1 second of user input.

- **SC-004**: All user inputs are validated with clear, actionable error messages within 500ms.

- **SC-005**: The application starts and presents the main menu within 2 seconds of execution.

## CLI Interaction Flow

### Main Menu Display

```
=== TODO LIST ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit

Enter your choice (1-7):
```

### Add Task Flow

```
Enter task description: [user input]
Task added successfully! (ID: 1)
```

### View Tasks Display

```
=== TASKS ===
[1] [ ] Buy groceries
[2] [ ] Call dentist
[3] [X] Finish report

3 tasks total
```

### Update Task Flow

```
Enter task ID to update: [user input]
Enter new description: [user input]
Task updated successfully!
```

### Delete Task Flow

```
Enter task ID to delete: [user input]
Task deleted successfully!
```

### Mark Complete Flow

```
Enter task ID to mark complete: [user input]
Task marked as complete!
```

### Mark Incomplete Flow

```
Enter task ID to mark incomplete: [user input]
Task marked as incomplete!
```

### Error Messages

| Scenario | Error Message |
|----------|---------------|
| Empty description | "Error: Description cannot be empty." |
| Non-existent ID | "Error: No task found with ID {id}." |
| Invalid ID format | "Error: Please enter a valid number." |
| Empty menu selection | "Error: Please enter a number between 1 and 7." |
| Invalid menu selection | "Error: Please enter a number between 1 and 7." |

## Out of Scope (Strict Constraints)

The following are explicitly NOT part of Phase I and MUST NOT be implemented:

- **Persistence**: No file I/O, database storage, or any form of data persistence
- **Authentication**: No user accounts, login, or access control
- **Web/API**: No HTTP server, REST API, web interface, or network concepts
- **Advanced Features**: No categories, tags, priorities, due dates, search, filtering, or sorting
- **Multiple Users**: Single user only, no session management
- **Future Phase Features**: No references to, or preparation for, Phases II-V
- **Configuration**: No config files, environment variables, or customization options

## Constitution Compliance

This specification complies with the Evolution of Todo Constitution:

- **Spec-Driven Development**: This spec defines WHAT Phase I delivers before any implementation
- **Agent Behavior Rules**: Implementation MUST follow this specification exactly
- **Phase Governance**: Phase I scope is strictly defined with no feature leakage
- **Technology Constraints**: Only Python in-memory data structures used; no databases, files, or web concepts
- **Quality Principles**: Clean architecture with clear separation of concerns

## Acceptance Checklist

Before Phase I is considered complete, all of the following MUST be verified:

- [ ] Application starts and displays main menu within 2 seconds
- [ ] User can add a task with valid description
- [ ] User receives error for empty task description
- [ ] User can view all tasks with correct formatting
- [ ] User sees empty list message when no tasks exist
- [ ] User can update task description with valid ID
- [ ] User receives error for non-existent task ID on update
- [ ] User receives error for empty description on update
- [ ] User can delete task with valid ID
- [ ] User receives error for non-existent task ID on delete
- [ ] User can mark task as complete
- [ ] User can mark task as incomplete
- [ ] User receives error for non-existent task ID on status change
- [ ] All inputs are validated with clear error messages
- [ ] Application exits cleanly on user request
- [ ] No persistence, databases, files, or web concepts implemented
- [ ] No advanced features (tags, categories, priorities, etc.) exist
