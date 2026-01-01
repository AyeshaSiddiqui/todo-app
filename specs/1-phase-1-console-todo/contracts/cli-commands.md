# CLI Command Contracts

**Feature**: Phase I Console Todo App
**Branch**: `1-phase-1-console-todo`
**Date**: 2026-01-01
**Phase**: 1 (Interface Contracts)

This document specifies the command-line interface contracts for the Phase I console todo application. Each command defines input format, expected output, error conditions, and usage examples.

---

## Command Overview

| Command | Purpose | Aliases | Priority |
|---------|---------|---------|----------|
| `create` | Create a new todo | `add`, `new`, `1` | P1 |
| `list` | View all todos | `view`, `show`, `all`, `2` | P1 |
| `view` | View a specific todo by ID | `get`, `3` | P2 |
| `complete` | Mark a todo as complete | `done`, `finish`, `4` | P2 |
| `update` | Update a todo's title | `edit`, `modify`, `5` | P3 |
| `delete` | Delete a todo | `remove`, `rm`, `6` | P4 |
| `help` | Display help menu | `?`, `h`, `7` | P1 |
| `exit` | Exit the application | `quit`, `q`, `0` | P1 |

**Note**: All commands are case-insensitive (`LIST`, `list`, `List` all work).

---

## Command: `create`

### Purpose
Create a new todo item with the specified title.

### Input Format
```
create <title>
```

**Parameters**:
- `<title>`: String, required, must be non-empty after stripping whitespace

### Process Flow
1. Prompt user: `"Enter todo title: "`
2. Read user input
3. Validate title (non-empty after strip)
4. Generate unique ID (auto-increment)
5. Create Todo object with status="pending"
6. Add to in-memory list
7. Display success message with ID

### Success Output
```
✓ Todo created successfully!
ID: 1
Title: Buy groceries
Status: pending
```

### Error Conditions

| Error | Condition | Message |
|-------|-----------|---------|
| Empty title | `title.strip() == ""` | `"Error: Todo title cannot be empty"` |
| Whitespace-only | `title == "   "` | `"Error: Todo title cannot be empty"` |

### Examples

**Example 1: Valid Creation**
```
Command: create
Enter todo title: Buy groceries
✓ Todo created successfully!
ID: 1
Title: Buy groceries
Status: pending
```

**Example 2: Empty Title Error**
```
Command: create
Enter todo title:
Error: Todo title cannot be empty
```

**Example 3: Whitespace Trimming**
```
Command: create
Enter todo title:   Call dentist
✓ Todo created successfully!
ID: 2
Title: Call dentist
Status: pending
```

### Validation Rules
- Title must contain at least one non-whitespace character
- Leading/trailing whitespace is automatically trimmed
- Title length: No explicit limit (practical limit ~500 chars for CLI display)
- Special characters allowed (e.g., "Review PR #42")

---

## Command: `list`

### Purpose
Display all todos in the system.

### Input Format
```
list
```

**Parameters**: None

### Process Flow
1. Retrieve all todos from in-memory list
2. If empty, display empty state message
3. If not empty, format and display table with ID, Title, Status
4. Show total count

### Success Output (With Todos)
```
┌────┬─────────────────────┬──────────┐
│ ID │ Title               │ Status   │
├────┼─────────────────────┼──────────┤
│ 1  │ Buy groceries       │ pending  │
│ 2  │ Call dentist        │ complete │
│ 3  │ Review PR #42       │ pending  │
└────┴─────────────────────┴──────────┘

Total: 3 todos (2 pending, 1 complete)
```

### Success Output (Empty List)
```
No todos found. Create your first todo to get started!
```

### Error Conditions
None (empty list is valid state, not an error)

### Examples

**Example 1: List with Multiple Todos**
```
Command: list

┌────┬─────────────────────┬──────────┐
│ ID │ Title               │ Status   │
├────┼─────────────────────┼──────────┤
│ 1  │ Buy groceries       │ pending  │
│ 2  │ Call dentist        │ complete │
└────┴─────────────────────┴──────────┘

Total: 2 todos (1 pending, 1 complete)
```

**Example 2: Empty List**
```
Command: list

No todos found. Create your first todo to get started!
```

### Display Rules
- Sort by ID (ascending)
- Truncate long titles at 50 characters (display "..." for truncated)
- Status displayed as lowercase ("pending" or "complete")
- Table borders using box-drawing characters (optional, fallback to ASCII)

---

## Command: `view`

### Purpose
Display detailed information about a specific todo by ID.

### Input Format
```
view <id>
```

**Parameters**:
- `<id>`: Integer, required, must be a valid todo ID

### Process Flow
1. Prompt user: `"Enter todo ID: "`
2. Read and parse ID input
3. Validate ID is numeric
4. Search for todo with matching ID
5. If found, display detailed information
6. If not found, display error

### Success Output
```
Todo Details
───────────────────────────────────
ID:      1
Title:   Buy groceries
Status:  pending
Created: 2026-01-01 10:30:00
```

### Error Conditions

| Error | Condition | Message |
|-------|-----------|---------|
| ID not found | No todo with given ID | `"Error: Todo with ID {id} not found"` |
| Invalid ID format | Non-numeric input | `"Error: Invalid ID. Please enter a number"` |
| Empty ID | User presses enter without input | `"Error: ID is required"` |

### Examples

**Example 1: View Existing Todo**
```
Command: view
Enter todo ID: 1

Todo Details
───────────────────────────────────
ID:      1
Title:   Buy groceries
Status:  pending
Created: 2026-01-01 10:30:00
```

**Example 2: Todo Not Found**
```
Command: view
Enter todo ID: 99

Error: Todo with ID 99 not found
```

**Example 3: Invalid ID Format**
```
Command: view
Enter todo ID: abc

Error: Invalid ID. Please enter a number
```

---

## Command: `complete`

### Purpose
Mark a todo as complete by ID.

### Input Format
```
complete <id>
```

**Parameters**:
- `<id>`: Integer, required, must be a valid todo ID

### Process Flow
1. Prompt user: `"Enter todo ID to mark as complete: "`
2. Read and parse ID input
3. Validate ID is numeric
4. Search for todo with matching ID
5. If found, set status to "complete"
6. Display success message
7. If not found, display error

### Success Output
```
✓ Todo marked as complete!
ID: 1 - Buy groceries
```

### Error Conditions

| Error | Condition | Message |
|-------|-----------|---------|
| ID not found | No todo with given ID | `"Error: Todo with ID {id} not found"` |
| Invalid ID format | Non-numeric input | `"Error: Invalid ID. Please enter a number"` |
| Empty ID | User presses enter without input | `"Error: ID is required"` |

### Examples

**Example 1: Mark Pending Todo as Complete**
```
Command: complete
Enter todo ID to mark as complete: 1

✓ Todo marked as complete!
ID: 1 - Buy groceries
```

**Example 2: Idempotent Operation (Already Complete)**
```
Command: complete
Enter todo ID to mark as complete: 1

✓ Todo marked as complete!
ID: 1 - Buy groceries

(Note: No error if already complete - idempotent behavior)
```

**Example 3: Todo Not Found**
```
Command: complete
Enter todo ID to mark as complete: 99

Error: Todo with ID 99 not found
```

### Behavioral Notes
- Idempotent: Marking an already-complete todo as complete succeeds without error
- Status change only: Does not modify title, ID, or created timestamp
- Phase I does not support "mark as incomplete" (reversal not implemented)

---

## Command: `update`

### Purpose
Update the title of an existing todo by ID.

### Input Format
```
update <id>
```

**Parameters**:
- `<id>`: Integer, required, must be a valid todo ID

### Process Flow
1. Prompt user: `"Enter todo ID to update: "`
2. Read and parse ID input
3. Validate ID is numeric and exists
4. If found, prompt: `"Enter new title: "`
5. Read new title
6. Validate new title (non-empty)
7. Update todo title
8. Display success message
9. If validation fails, display error

### Success Output
```
✓ Todo updated successfully!
ID: 1
Old Title: Buy groceries
New Title: Buy organic groceries
```

### Error Conditions

| Error | Condition | Message |
|-------|-----------|---------|
| ID not found | No todo with given ID | `"Error: Todo with ID {id} not found"` |
| Invalid ID format | Non-numeric input | `"Error: Invalid ID. Please enter a number"` |
| Empty new title | `title.strip() == ""` | `"Error: Todo title cannot be empty"` |
| Empty ID | User presses enter without ID input | `"Error: ID is required"` |

### Examples

**Example 1: Update Todo Title**
```
Command: update
Enter todo ID to update: 1
Enter new title: Buy organic groceries

✓ Todo updated successfully!
ID: 1
Old Title: Buy groceries
New Title: Buy organic groceries
```

**Example 2: Empty Title Error**
```
Command: update
Enter todo ID to update: 1
Enter new title:

Error: Todo title cannot be empty
```

**Example 3: Todo Not Found**
```
Command: update
Enter todo ID to update: 99

Error: Todo with ID 99 not found
```

### Behavioral Notes
- Updates title only (status and created timestamp unchanged)
- Whitespace automatically trimmed from new title
- Can update completed todos (status remains "complete")

---

## Command: `delete`

### Purpose
Delete a todo by ID.

### Input Format
```
delete <id>
```

**Parameters**:
- `<id>`: Integer, required, must be a valid todo ID

### Process Flow
1. Prompt user: `"Enter todo ID to delete: "`
2. Read and parse ID input
3. Validate ID is numeric
4. Search for todo with matching ID
5. If found, confirm deletion: `"Delete todo '{title}'? (y/n): "`
6. If confirmed, remove from list
7. Display success message
8. If not found, display error

### Success Output
```
Delete todo 'Buy groceries'? (y/n): y

✓ Todo deleted successfully!
ID: 1 - Buy groceries
```

### Error Conditions

| Error | Condition | Message |
|-------|-----------|---------|
| ID not found | No todo with given ID | `"Error: Todo with ID {id} not found"` |
| Invalid ID format | Non-numeric input | `"Error: Invalid ID. Please enter a number"` |
| Empty ID | User presses enter without input | `"Error: ID is required"` |
| Deletion cancelled | User enters 'n' at confirmation | `"Deletion cancelled"` |

### Examples

**Example 1: Delete Todo (Confirmed)**
```
Command: delete
Enter todo ID to delete: 1

Delete todo 'Buy groceries'? (y/n): y

✓ Todo deleted successfully!
ID: 1 - Buy groceries
```

**Example 2: Delete Todo (Cancelled)**
```
Command: delete
Enter todo ID to delete: 1

Delete todo 'Buy groceries'? (y/n): n

Deletion cancelled
```

**Example 3: Todo Not Found**
```
Command: delete
Enter todo ID to delete: 99

Error: Todo with ID 99 not found
```

### Behavioral Notes
- Requires confirmation to prevent accidental deletion
- IDs of remaining todos are preserved (no re-numbering)
- Deleted IDs are never reused in the session

---

## Command: `help`

### Purpose
Display a help menu showing all available commands.

### Input Format
```
help
```

**Parameters**: None

### Process Flow
1. Display formatted help menu with all commands
2. Return to main menu

### Success Output
```
═══════════════════════════════════════════════════════
               PHASE I CONSOLE TODO APP
               Available Commands
═══════════════════════════════════════════════════════

  1. create     - Create a new todo
  2. list       - View all todos
  3. view       - View a specific todo by ID
  4. complete   - Mark a todo as complete
  5. update     - Update a todo's title
  6. delete     - Delete a todo
  7. help       - Display this help menu
  0. exit       - Exit the application

───────────────────────────────────────────────────────
Commands are case-insensitive. Type a command or number.
═══════════════════════════════════════════════════════
```

### Error Conditions
None

### Examples

**Example 1: Display Help**
```
Command: help

[Help menu displayed as shown above]
```

---

## Command: `exit`

### Purpose
Exit the application gracefully.

### Input Format
```
exit
```

**Parameters**: None

### Process Flow
1. Display warning: `"All todos will be lost. Exit? (y/n): "`
2. Read confirmation input
3. If 'y', display goodbye message and terminate
4. If 'n', return to main menu

### Success Output
```
All todos will be lost. Exit? (y/n): y

Thank you for using Phase I Console Todo App!
Goodbye!
```

### Error Conditions
None (cancellation returns to menu, not an error)

### Examples

**Example 1: Exit (Confirmed)**
```
Command: exit

All todos will be lost. Exit? (y/n): y

Thank you for using Phase I Console Todo App!
Goodbye!

[Application terminates]
```

**Example 2: Exit (Cancelled)**
```
Command: exit

All todos will be lost. Exit? (y/n): n

Exit cancelled. Returning to menu.
```

### Behavioral Notes
- Requires confirmation to prevent accidental data loss
- No data is saved (expected behavior per Phase I spec)
- Graceful shutdown (no abrupt termination)

---

## Global Input Rules

### Case Sensitivity
- Commands: Case-insensitive (`LIST`, `list`, `List` all work)
- Todo titles: Case-preserved (stored as entered)

### Whitespace Handling
- Leading/trailing whitespace in commands: Stripped (ignored)
- Leading/trailing whitespace in titles: Stripped (trimmed)
- Internal whitespace in titles: Preserved

### Special Characters
- Commands: Alphanumeric only
- Titles: All printable characters allowed (including emojis, unicode)

### Input Validation
- Numeric IDs: Must be valid integers (no floats, no strings)
- Required fields: Cannot be empty or whitespace-only
- Invalid commands: Display `"Error: Unknown command '{command}'. Type 'help' for available commands."`

---

## Error Message Standards

All error messages follow this format:

```
Error: <Clear description of what went wrong>
```

**Characteristics**:
- Start with "Error:" prefix
- Use plain English (no technical jargon)
- Be specific (include ID, field name, etc.)
- Suggest corrective action when applicable
- No stack traces or technical details shown to user

---

## Phase II Migration Notes

These CLI commands will inform the REST API design in Phase II:

| CLI Command | Future API Endpoint | HTTP Method |
|-------------|---------------------|-------------|
| `create` | `POST /todos` | POST |
| `list` | `GET /todos` | GET |
| `view` | `GET /todos/{id}` | GET |
| `complete` | `PATCH /todos/{id}/complete` | PATCH |
| `update` | `PUT /todos/{id}` | PUT |
| `delete` | `DELETE /todos/{id}` | DELETE |

**Consistency Principle**: API endpoint behavior will mirror CLI command behavior (same validation rules, same error conditions).

---

## References

- Spec: `specs/1-phase-1-console-todo/spec.md` (User Stories & Acceptance Scenarios)
- Data Model: `specs/1-phase-1-console-todo/data-model.md` (Validation Rules)
- Research: `specs/1-phase-1-console-todo/research.md` (Decision 4: Command Interface)
