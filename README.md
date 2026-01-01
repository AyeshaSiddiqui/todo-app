# Phase I Console Todo App

A simple, in-memory todo application built with Python 3.13+ that demonstrates clean architecture and separation of concerns.

## Overview

This is Phase I of a progressive todo application that will evolve through multiple phases:
- **Phase I** (Current): Console application with in-memory storage
- **Phase II** (Future): Full-stack web application with database
- **Phase III** (Future): AI-powered chatbot interface
- **Phase IV** (Future): Kubernetes deployment
- **Phase V** (Future): Cloud-native with advanced features

## Prerequisites

- Python 3.13 or higher
- Terminal/console access
- No external dependencies required (uses Python standard library only)

## Quick Start

### Installation

```bash
# Clone or download this repository
cd q4-h-2-ph-1

# No dependencies to install!
```

### Running the Application

```bash
python phase1-console/main.py
```

## Features

- ✅ **Create** todos with titles
- ✅ **View** all todos in a formatted list
- ✅ **Mark** todos as complete
- ✅ **Update** todo titles
- ✅ **Delete** todos
- ✅ **Help** menu for available commands
- ✅ **Error handling** for invalid operations

## Usage

When you launch the application, you'll see a menu with options:

```
=== Todo Application ===
1. Create new todo
2. View all todos
3. Mark todo as complete
4. Update todo title
5. Delete todo
6. Help
7. Exit

Your choice:
```

### Example Session

```bash
Your choice: 1
Enter todo title: Buy groceries
✓ Todo created with ID 1

Your choice: 2
ID | Title          | Status
---|----------------|----------
1  | Buy groceries  | pending

Your choice: 3
Enter todo ID: 1
✓ Todo 1 marked as complete

Your choice: 7
Goodbye! All data will be lost.
```

## Project Structure

```
phase1-console/
├── main.py              # Entry point and command router
├── todo_model.py        # Todo entity (dataclass)
├── todo_service.py      # Business logic (CRUD operations)
└── cli_interface.py     # CLI presentation layer

tests/
└── manual/
    └── test_scenarios.md  # Manual test scenarios

README.md                # This file
```

## Architecture

This application follows clean architecture principles:
- **Model Layer** (`todo_model.py`): Defines the Todo entity
- **Service Layer** (`todo_service.py`): Contains business logic, reusable in Phase II
- **Presentation Layer** (`cli_interface.py`): CLI-specific UI logic
- **Controller** (`main.py`): Command routing and main loop

The service and model layers are designed to be reused in Phase II when we add web capabilities.

## Important Notes

### Data Persistence
⚠️ **All todo data is stored in memory only and will be lost when you exit the application.**
This is intentional for Phase I. Data persistence will be added in Phase II with database support.

### Performance
- Handles 100+ todos efficiently (operations complete in <1 second)
- Fast startup time (<500ms)
- Suitable for personal task management

### Compatibility
- Works on Windows, macOS, and Linux
- Requires Python 3.13+ (uses standard library features)
- No platform-specific code

## Development

### Code Quality
- Type hints on all functions
- PEP 8 compliant
- Self-documenting code with minimal comments
- Modular design with single responsibilities

### Testing
Manual testing is used for Phase I. Test scenarios are documented in `tests/manual/test_scenarios.md`.

To test manually:
1. Launch the application
2. Execute each test scenario from the test document
3. Verify expected outcomes

## Phase II Migration Notes

The service and model layers (`todo_service.py` and `todo_model.py`) are designed to be extracted and adapted for Phase II:
- `Todo` dataclass can be converted to SQLModel
- `TodoService` can be wrapped by FastAPI endpoints
- Business logic and validation rules will remain consistent

Phase I will remain functional in the `phase1-console/` directory when Phase II adds `backend/` and `frontend/` directories.

## Troubleshooting

### "Python not found"
Install Python 3.13+ from [python.org](https://www.python.org/)

### "No module named X"
Ensure you're using Python 3.13+ - all imports are from the Python standard library.

### Data lost on exit
This is expected behavior for Phase I. Use Phase II (web application with database) if you need persistence.

## License

MIT License - See project repository for details.

## Authors

Built as a demonstration of agentic development workflows and clean architecture principles.
