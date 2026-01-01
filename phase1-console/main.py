"""Main entry point for Phase I console todo application.

This module contains the command loop and routes user commands to
the appropriate service methods via the CLI interface.
"""

from todo_service import TodoService
from cli_interface import (
    display_menu,
    display_todos,
    display_empty_message,
    prompt_for_title,
    prompt_for_id
)


def main() -> None:
    """Main application loop."""
    service = TodoService()

    while True:
        display_menu()
        choice = input("Your choice: ").strip()

        if choice == '1':
            # Create new todo
            title = prompt_for_title()
            try:
                todo = service.create(title)
                print(f"\n✓ Todo created with ID {todo.id}\n")
            except ValueError as e:
                print(f"\n✗ Error: {e}\n")

        elif choice == '2':
            # View all todos
            todos = service.list()
            if todos:
                display_todos(todos)
            else:
                display_empty_message()

        elif choice == '3':
            # Mark todo as complete
            try:
                todo_id = prompt_for_id()
                service.mark_complete(todo_id)
                print(f"\n✓ Todo {todo_id} marked as complete\n")
            except ValueError as e:
                print(f"\n✗ Error: {e}\n")

        elif choice == '4':
            # Update todo title
            try:
                todo_id = prompt_for_id()
                new_title = prompt_for_title()
                service.update(todo_id, new_title)
                print(f"\n✓ Todo {todo_id} updated\n")
            except ValueError as e:
                print(f"\n✗ Error: {e}\n")

        elif choice == '5':
            # Delete todo
            try:
                todo_id = prompt_for_id()
                service.delete(todo_id)
                print(f"\n✓ Todo {todo_id} deleted\n")
            except ValueError as e:
                print(f"\n✗ Error: {e}\n")

        elif choice == '6' or choice.lower() == 'help':
            # Show help (re-display menu)
            continue

        elif choice == '7' or choice.lower() == 'exit' or choice.lower() == 'quit':
            # Exit application
            print("\nGoodbye! All data will be lost.")
            break

        else:
            # Invalid command
            print(f"\n✗ Error: Unknown command '{choice}'. Please enter 1-7 or type 'help'.\n")


if __name__ == "__main__":
    main()
