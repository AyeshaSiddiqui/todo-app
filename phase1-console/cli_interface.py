"""CLI presentation layer for Phase I console application.

This module handles all console I/O, menu display, and output formatting.
This layer is Phase I-specific and will not be reused in Phase II.
"""

from typing import List
from todo_model import Todo


def display_menu() -> None:
    """Display the main command menu."""
    print("\n=== Todo Application ===")
    print("1. Create new todo")
    print("2. View all todos")
    print("3. Mark todo as complete")
    print("4. Update todo title")
    print("5. Delete todo")
    print("6. Help")
    print("7. Exit")
    print()


def display_todos(todos: List[Todo]) -> None:
    """Display todos in a formatted table.

    Args:
        todos: List of Todo objects to display
    """
    print("\nID | Title          | Status")
    print("---|----------------|----------")
    for todo in todos:
        # Truncate long titles to 14 characters
        title = todo.title[:14] if len(todo.title) > 14 else todo.title
        print(f"{todo.id:<2} | {title:<14} | {todo.status}")
    print()


def display_empty_message() -> None:
    """Display message when no todos exist."""
    print("\nNo todos found.\n")


def prompt_for_title() -> str:
    """Prompt user for todo title.

    Returns:
        The entered title (may be empty)
    """
    return input("Enter todo title: ").strip()


def prompt_for_id() -> int:
    """Prompt user for todo ID.

    Returns:
        The entered ID as an integer

    Raises:
        ValueError: If input cannot be converted to integer
    """
    id_str = input("Enter todo ID: ").strip()
    return int(id_str)


def display_confirmation(message: str) -> None:
    """Display a success confirmation message.

    Args:
        message: The confirmation message to display
    """
    print(f"\n✓ {message}\n")


def display_error(message: str) -> None:
    """Display an error message.

    Args:
        message: The error message to display
    """
    print(f"\n✗ Error: {message}\n")
