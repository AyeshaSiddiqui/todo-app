# Quickstart Guide: Phase I Console Todo App

**Feature**: Phase I Console Todo App
**Branch**: `1-phase-1-console-todo`
**Date**: 2026-01-01

Get started with the Phase I Console Todo App in under 5 minutes. This guide covers installation, running the app, and a sample usage session.

---

## Prerequisites

### Required
- **Python 3.13+** installed on your system
- **Terminal/Command Prompt** access
- **Text editor** (for viewing code, optional)

### Verify Python Installation

**macOS/Linux**:
```bash
python3 --version
```

**Windows**:
```cmd
python --version
```

Expected output: `Python 3.13.x` (or higher)

**If Python is not installed**:
- Download from [python.org](https://www.python.org/downloads/)
- Ensure "Add Python to PATH" is checked during installation (Windows)

---

## Installation

### Option 1: Clone Repository (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd <repository-name>

# Navigate to Phase I directory
cd phase1-console
```

### Option 2: Download Source Files

1. Download `phase1-console/` directory
2. Extract to a local folder
3. Open terminal in that folder

---

## Running the Application

### Start the App

**macOS/Linux**:
```bash
python3 main.py
```

**Windows**:
```cmd
python main.py
```

### Expected Output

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

Enter command:
```

---

## Sample Usage Session

### Scenario: Managing Daily Tasks

**Step 1: Create Your First Todo**
```
Enter command: create
Enter todo title: Buy groceries

✓ Todo created successfully!
ID: 1
Title: Buy groceries
Status: pending
```

**Step 2: Add More Todos**
```
Enter command: create
Enter todo title: Call dentist

✓ Todo created successfully!
ID: 2
Title: Call dentist
Status: pending

Enter command: create
Enter todo title: Review PR #42

✓ Todo created successfully!
ID: 3
Title: Review PR #42
Status: pending
```

**Step 3: View All Todos**
```
Enter command: list

┌────┬─────────────────────┬──────────┐
│ ID │ Title               │ Status   │
├────┼─────────────────────┼──────────┤
│ 1  │ Buy groceries       │ pending  │
│ 2  │ Call dentist        │ pending  │
│ 3  │ Review PR #42       │ pending  │
└────┴─────────────────────┴──────────┘

Total: 3 todos (3 pending, 0 complete)
```

**Step 4: Mark a Todo as Complete**
```
Enter command: complete
Enter todo ID to mark as complete: 1

✓ Todo marked as complete!
ID: 1 - Buy groceries
```

**Step 5: View Updated List**
```
Enter command: list

┌────┬─────────────────────┬──────────┐
│ ID │ Title               │ Status   │
├────┼─────────────────────┼──────────┤
│ 1  │ Buy groceries       │ complete │
│ 2  │ Call dentist        │ pending  │
│ 3  │ Review PR #42       │ pending  │
└────┴─────────────────────┴──────────┘

Total: 3 todos (2 pending, 1 complete)
```

**Step 6: Update a Todo**
```
Enter command: update
Enter todo ID to update: 3
Enter new title: Review and merge PR #42

✓ Todo updated successfully!
ID: 3
Old Title: Review PR #42
New Title: Review and merge PR #42
```

**Step 7: View Specific Todo**
```
Enter command: view
Enter todo ID: 3

Todo Details
───────────────────────────────────
ID:      3
Title:   Review and merge PR #42
Status:  pending
Created: 2026-01-01 10:45:00
```

**Step 8: Delete a Todo**
```
Enter command: delete
Enter todo ID to delete: 2

Delete todo 'Call dentist'? (y/n): y

✓ Todo deleted successfully!
ID: 2 - Call dentist
```

**Step 9: Exit the Application**
```
Enter command: exit

All todos will be lost. Exit? (y/n): y

Thank you for using Phase I Console Todo App!
Goodbye!
```

---

## Quick Command Reference

### Essential Commands

| Command | Purpose | Example |
|---------|---------|---------|
| `create` | Add new todo | `create` → enter title |
| `list` | Show all todos | `list` |
| `complete` | Mark done | `complete` → enter ID |
| `exit` | Quit app | `exit` → confirm |

### Advanced Commands

| Command | Purpose | Example |
|---------|---------|---------|
| `view` | Show todo details | `view` → enter ID |
| `update` | Change title | `update` → enter ID → enter new title |
| `delete` | Remove todo | `delete` → enter ID → confirm |
| `help` | Show command list | `help` |

### Tips
- Commands are case-insensitive (`LIST` = `list` = `List`)
- Use numbers as shortcuts (e.g., `1` for create, `2` for list)
- Type `help` anytime to see available commands

---

## Troubleshooting

### Problem: "Python not found" error

**Symptoms**:
```
'python' is not recognized as an internal or external command
```

**Solutions**:
1. Use `python3` instead of `python` (macOS/Linux)
2. Add Python to PATH (Windows)
3. Reinstall Python with "Add to PATH" checked

### Problem: "No module named X" error

**Cause**: The application only uses Python standard library. This error indicates a code issue.

**Solution**: Ensure you're running the correct version of the code from the repository.

### Problem: Application crashes on invalid input

**Expected Behavior**: App should display error message and return to menu, not crash.

**Solution**: Report bug with steps to reproduce.

### Problem: Data not saving between sessions

**Expected Behavior**: This is intentional. Phase I uses in-memory storage only. All data is lost when you exit.

**Workaround**: Keep the application running during your work session. Phase II (web version) will include persistent storage.

### Problem: Commands not working

**Checklist**:
- ✓ Are you using a supported command? Type `help` to see the list.
- ✓ Did you press Enter after typing the command?
- ✓ Is the command spelled correctly? (Note: case doesn't matter)

**Example of invalid command**:
```
Enter command: ad

Error: Unknown command 'ad'. Type 'help' for available commands.
```

### Problem: Can't delete or update todos

**Common Cause**: Using an invalid or non-existent ID.

**Solution**: Use `list` command first to see valid IDs, then use the correct ID.

**Example**:
```
Enter command: delete
Enter todo ID to delete: 99

Error: Todo with ID 99 not found

[Use 'list' to see available IDs]
```

---

## Next Steps

### For Reviewers
- Review code structure in `phase1-console/` directory
- Check `specs/1-phase-1-console-todo/spec.md` for full requirements
- See `specs/1-phase-1-console-todo/plan.md` for architecture decisions
- Test acceptance scenarios from `specs/1-phase-1-console-todo/spec.md` (User Stories section)

### For Developers
- Run manual tests from `tests/manual/test_scenarios.md`
- Review data model in `specs/1-phase-1-console-todo/data-model.md`
- Check CLI contracts in `specs/1-phase-1-console-todo/contracts/cli-commands.md`
- Prepare for Phase II (web application) by understanding service layer design

### For Users
- Experiment with all commands to understand functionality
- Try edge cases (empty titles, invalid IDs, etc.)
- Provide feedback on user experience

---

## File Structure Overview

```
phase1-console/
├── main.py              # Entry point (start here)
├── todo_model.py        # Todo data structure
├── todo_service.py      # Business logic (create, read, update, delete)
└── cli_interface.py     # User interface (menus, prompts)

specs/1-phase-1-console-todo/
├── spec.md              # Full requirements
├── plan.md              # Architecture and design
├── data-model.md        # Data structures and validation
├── research.md          # Design decisions
├── quickstart.md        # This file
└── contracts/
    └── cli-commands.md  # Detailed command specifications
```

---

## Important Notes

### Data Persistence
⚠️ **All data is lost when you exit the application.** This is expected behavior for Phase I.
- Data exists only in memory
- No files are created
- No database is used
- Phase II will add persistent storage

### Performance
- The app is optimized for up to 1,000 todos
- All operations complete in under 1 second
- Startup is instant (<500ms)

### Compatibility
- Tested on Python 3.13+
- Works on Windows, macOS, and Linux
- No external dependencies required
- No internet connection needed

---

## Support

### Questions?
- Check `specs/1-phase-1-console-todo/contracts/cli-commands.md` for detailed command documentation
- Review `specs/1-phase-1-console-todo/data-model.md` for data structure details

### Found a Bug?
- Document steps to reproduce
- Include command sequence and error message
- Note your Python version and operating system

### Want to Contribute?
- Phase I is feature-complete per specification
- Focus contributions on Phase II (web application)
- See `specs/1-phase-1-console-todo/plan.md` for Phase II migration notes

---

## Learning Resources

### Understanding the Code
- **Model** (`todo_model.py`): Data structure definitions
- **Service** (`todo_service.py`): Business logic (reusable in Phase II)
- **View** (`cli_interface.py`): User interface (CLI-specific)
- **Controller** (`main.py`): Command routing and application flow

### Design Principles Applied
- **Separation of Concerns**: Each file has a single responsibility
- **YAGNI**: No unnecessary features or abstractions
- **Simplicity First**: In-memory storage, no external dependencies
- **Modularity**: Service layer can be reused in Phase II web backend

---

## Ready to Start?

```bash
cd phase1-console
python3 main.py
```

**First command to try**: `help` (to see all available commands)

**Have fun managing your todos!** 📝
