# Data Model: Phase I Console Todo App

**Feature**: Phase I Console Todo App
**Branch**: `1-phase-1-console-todo`
**Date**: 2026-01-01
**Phase**: 1 (Data Model & Interface Contracts)

This document defines the data structures, validation rules, state transitions, and business rules for the Phase I console todo application.

---

## Todo Entity

The `Todo` entity represents a single task item in the todo list.

### Attributes

| Attribute | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `id` | `int` | Yes | Auto-generated | Unique identifier, auto-incremented starting from 1 |
| `title` | `str` | Yes | None | Task description, must be non-empty after stripping whitespace |
| `status` | `str` | Yes | `"pending"` | Current state: `"pending"` or `"complete"` |
| `created` | `datetime` | Yes | `datetime.now()` | Timestamp when todo was created (ISO 8601 format) |

### Python Implementation (Dataclass)

```python
from dataclasses import dataclass, field
from datetime import datetime

# Status constants
STATUS_PENDING = "pending"
STATUS_COMPLETE = "complete"

@dataclass
class Todo:
    """Represents a single todo item."""
    id: int
    title: str
    status: str = STATUS_PENDING
    created: datetime = field(default_factory=datetime.now)
```

### Constraints

- **ID**: Must be positive integer (>= 1), unique across all todos in a session
- **Title**: Must contain at least one non-whitespace character (length >= 1 after `.strip()`)
- **Status**: Must be exactly `"pending"` or `"complete"` (case-sensitive)
- **Created**: Must be valid datetime, automatically set on creation, immutable

---

## Validation Rules

### Title Validation

**Rule**: Title must not be empty or whitespace-only

**Invalid Examples**:
- `""` (empty string)
- `"   "` (whitespace only)
- `"\t\n"` (tabs and newlines only)

**Valid Examples**:
- `"Buy groceries"`
- `"  Call mom  "` (whitespace trimmed to "Call mom")
- `"Task #1"` (special characters allowed)

**Error Message**: `"Error: Todo title cannot be empty"`

**Validation Logic**:
```python
def validate_title(title: str) -> bool:
    return bool(title.strip())
```

### Status Validation

**Rule**: Status must be one of the predefined constants

**Valid Values**:
- `STATUS_PENDING` (`"pending"`)
- `STATUS_COMPLETE` (`"complete"`)

**Invalid Examples**:
- `"Pending"` (wrong case)
- `"done"` (not a valid status)
- `""` (empty)

**Error Message**: `"Error: Invalid status. Must be 'pending' or 'complete'"`

**Validation Logic**:
```python
def validate_status(status: str) -> bool:
    return status in [STATUS_PENDING, STATUS_COMPLETE]
```

### ID Validation (Internal)

**Rule**: ID must be positive integer

**Valid Values**: `1, 2, 3, ..., n`

**Invalid Examples**: `0, -1, "abc", None`

**Note**: ID validation is internal (auto-generated). User-provided IDs are validated for existence only.

---

## State Transitions

### Todo Status State Machine

```
┌─────────────┐
│   CREATED   │
│  (initial)  │
└──────┬──────┘
       │
       ▼
┌─────────────┐         ┌──────────────┐
│   PENDING   │────────>│   COMPLETE   │
│  (default)  │         │   (terminal) │
└─────────────┘         └──────────────┘
       ▲                        │
       │                        │
       └────────────────────────┘
           (status can toggle)
```

### Valid Transitions

| From State | To State | Trigger | Allowed? |
|------------|----------|---------|----------|
| *None* | `pending` | Create todo | ✅ Always (default) |
| `pending` | `complete` | Mark complete | ✅ Always |
| `complete` | `pending` | Mark incomplete (toggle) | ✅ Optional (Phase I: idempotent, no effect) |
| `pending` | `pending` | Mark complete again | ✅ Idempotent (no-op) |
| `complete` | `complete` | Mark complete again | ✅ Idempotent (no-op) |

### Transition Rules

1. **Creation**: All todos start in `pending` status
2. **Completion**: Marking as complete is idempotent (can be called multiple times safely)
3. **No Reversal (Phase I)**: Phase I implementation treats "mark complete" as idempotent (no explicit "mark incomplete" command)
4. **Immutability**: Once created, only `title` and `status` can be modified; `id` and `created` are immutable

---

## Business Rules

### BR-001: Unique ID Assignment
- **Rule**: Each todo must have a globally unique ID within the application session
- **Implementation**: Auto-incrementing counter starting at 1
- **Enforcement**: TodoService maintains `_next_id` counter; incremented on each create
- **Consequence**: Deleting todo ID 5 does not make ID 5 available for reuse

### BR-002: Title Uniqueness Not Required
- **Rule**: Multiple todos can have identical titles
- **Rationale**: Users may want to track repeated tasks (e.g., "Water plants" daily)
- **Consequence**: Todos are identified by ID only, not by title

### BR-003: Case-Insensitive Commands
- **Rule**: User commands must be accepted in any case (e.g., "LIST", "list", "List" all work)
- **Implementation**: Convert user input to lowercase before command dispatch
- **Scope**: Applies to commands only, not todo titles (titles preserve case)

### BR-004: Whitespace Trimming
- **Rule**: Leading and trailing whitespace in todo titles is automatically removed
- **Example**: Input `"  Buy milk  "` stored as `"Buy milk"`
- **Rationale**: Improve data quality and UX (users don't need to manually trim)
- **Scope**: Applied on create and update operations

### BR-005: Non-Existent ID Error Handling
- **Rule**: Operations on non-existent IDs must fail gracefully with clear error message
- **Error Message**: `"Error: Todo with ID {id} not found"`
- **Behavior**: Display error and return to menu (do not crash, do not modify data)
- **Applies To**: View by ID, Update, Delete, Mark Complete

### BR-006: Empty List Handling
- **Rule**: Viewing empty todo list displays user-friendly message, not error
- **Message**: `"No todos found. Create your first todo to get started!"`
- **Rationale**: Empty state is valid, not an error condition

### BR-007: Data Isolation (Session Scope)
- **Rule**: All todos exist only in memory for the duration of the application session
- **Consequence**: Exiting application permanently deletes all todos (expected behavior per spec)
- **User Warning**: Display warning on exit: "All todos will be lost. Exit? (y/n)"

### BR-008: ID Preservation After Deletion
- **Rule**: Deleting a todo does not affect IDs of remaining todos
- **Example**: If list has IDs [1, 2, 3, 4, 5] and ID 3 is deleted, remaining IDs are [1, 2, 4, 5]
- **Rationale**: Stable references for users (ID 4 remains ID 4 throughout session)

### BR-009: Immutable Timestamps
- **Rule**: The `created` timestamp cannot be modified after creation
- **Rationale**: Preserve audit trail of when task was originally created
- **Future**: Phase II may add `updated` timestamp for modification tracking

### BR-010: Operation Atomicity
- **Rule**: Each operation (create, update, delete, mark complete) succeeds or fails completely
- **Implementation**: Operations modify data structure only if all validations pass
- **Consequence**: Partial updates are not possible (e.g., can't mark non-existent todo as complete without error)

---

## Data Storage Structure

### In-Memory Collection

**Type**: `List[Todo]`

**Initialization**:
```python
todos: List[Todo] = []
next_id: int = 1
```

**Operations**:
- **Create**: `todos.append(Todo(id=next_id, title=title)); next_id += 1`
- **Read All**: `return todos[:]` (return copy)
- **Read One**: `return next((t for t in todos if t.id == id), None)`
- **Update**: Find by ID, modify in place
- **Delete**: `todos.remove(todo)` or `todos = [t for t in todos if t.id != id]`
- **Filter**: `[t for t in todos if t.status == STATUS_PENDING]`

**Complexity**:
- Create: O(1)
- Read All: O(n)
- Read One: O(n) - acceptable for <1000 items
- Update: O(n) find + O(1) modify
- Delete: O(n)

---

## Validation Summary

| Field | Validation | Error Message |
|-------|------------|---------------|
| `title` on create | Not empty after strip | "Error: Todo title cannot be empty" |
| `title` on update | Not empty after strip | "Error: Todo title cannot be empty" |
| `status` | One of `"pending"` or `"complete"` | "Error: Invalid status" |
| `id` on operations | Exists in collection | "Error: Todo with ID {id} not found" |

---

## Example Data

### Valid Todo Examples

```python
# Newly created todo
Todo(id=1, title="Buy groceries", status="pending", created=datetime(2026, 1, 1, 10, 30, 0))

# Completed todo
Todo(id=2, title="Call dentist", status="complete", created=datetime(2026, 1, 1, 9, 15, 0))

# Todo with special characters
Todo(id=3, title="Review PR #42", status="pending", created=datetime(2026, 1, 1, 11, 0, 0))
```

### Invalid Todo Examples (Would Fail Validation)

```python
# Empty title
Todo(id=1, title="", status="pending")  # ValidationError

# Invalid status
Todo(id=1, title="Task", status="done")  # ValidationError

# Negative ID (internal check)
Todo(id=-1, title="Task", status="pending")  # Should never occur (auto-generated)
```

---

## Phase II Migration Notes

When migrating to Phase II (web application with database):

1. **Todo entity**: Convert `@dataclass` to SQLModel class
2. **ID generation**: Replace counter with database auto-increment
3. **Status**: Consider Enum type for database storage
4. **Timestamps**: Add `updated` field for modification tracking
5. **Storage**: Replace `List[Todo]` with SQLAlchemy queries
6. **Validation**: Same rules apply, move to Pydantic models for API validation

**Backward Compatibility**: Phase I CLI can continue using dataclass while Phase II uses SQLModel (different storage backends, same business logic).

---

## References

- Spec: `specs/1-phase-1-console-todo/spec.md` (FR-001 through FR-015)
- Research: `specs/1-phase-1-console-todo/research.md` (Decision 1: Data Structure)
- Constitution: `.specify/memory/constitution.md` (Principle VI: Consistency Across Phases)
