"""Todo business logic service for Phase I console application.

This module contains the TodoService class with all CRUD operations.
Designed to be phase-agnostic and reusable in Phase II (no CLI dependencies).
"""

from typing import List
from todo_model import Todo, STATUS_PENDING, STATUS_COMPLETE


class TodoService:
    """Manages todo items and provides business logic operations.

    This service is phase-agnostic and contains no CLI-specific code,
    making it reusable in Phase II web application.
    """

    def __init__(self):
        """Initialize todo service with empty list and ID counter."""
        self.todos: List[Todo] = []
        self.next_id: int = 1

    def create(self, title: str) -> Todo:
        """Create a new todo item.

        Args:
            title: The todo title (must be non-empty after stripping)

        Returns:
            The created Todo object

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        # Validate title
        if not title.strip():
            raise ValueError("Todo title cannot be empty")

        # Create new todo
        todo = Todo(
            id=self.next_id,
            title=title.strip(),
            status=STATUS_PENDING
        )

        # Add to list and increment ID
        self.todos.append(todo)
        self.next_id += 1

        return todo

    def list(self) -> List[Todo]:
        """Return all todos.

        Returns:
            List of all Todo objects
        """
        return self.todos

    def mark_complete(self, todo_id: int) -> None:
        """Mark a todo as complete.

        Args:
            todo_id: ID of the todo to mark as complete

        Raises:
            ValueError: If todo with given ID is not found
        """
        for todo in self.todos:
            if todo.id == todo_id:
                todo.status = STATUS_COMPLETE
                return

        raise ValueError(f"Todo with ID {todo_id} not found")

    def update(self, todo_id: int, new_title: str) -> None:
        """Update a todo's title.

        Args:
            todo_id: ID of the todo to update
            new_title: New title for the todo (must be non-empty after stripping)

        Raises:
            ValueError: If todo with given ID is not found or new_title is empty
        """
        # Validate new title
        if not new_title.strip():
            raise ValueError("Todo title cannot be empty")

        # Find and update todo
        for todo in self.todos:
            if todo.id == todo_id:
                todo.title = new_title.strip()
                return

        raise ValueError(f"Todo with ID {todo_id} not found")

    def delete(self, todo_id: int) -> None:
        """Delete a todo.

        Args:
            todo_id: ID of the todo to delete

        Raises:
            ValueError: If todo with given ID is not found
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                self.todos.pop(i)
                return

        raise ValueError(f"Todo with ID {todo_id} not found")
