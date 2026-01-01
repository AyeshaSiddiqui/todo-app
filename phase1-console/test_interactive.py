"""Interactive test simulation for main.py.

This script simulates user input to test the main application flow
without requiring manual interaction.
"""

import sys
from io import StringIO
from unittest.mock import patch
import main

def test_scenario_1():
    """Test Scenario: Create todos, view list, mark complete, update, delete."""

    # Simulate user input sequence
    user_inputs = [
        "1",                    # Create new todo
        "Buy groceries",        # Title
        "1",                    # Create another
        "Write report",         # Title
        "1",                    # Create another
        "Call dentist",         # Title
        "2",                    # View all todos
        "3",                    # Mark complete
        "1",                    # Todo ID 1
        "2",                    # View all (verify status changed)
        "4",                    # Update todo
        "2",                    # Todo ID 2
        "Write quarterly report",  # New title
        "2",                    # View all (verify update)
        "5",                    # Delete todo
        "3",                    # Todo ID 3
        "2",                    # View all (verify deletion)
        "7"                     # Exit
    ]

    # Redirect stdin and stdout
    with patch('sys.stdin', StringIO('\n'.join(user_inputs))):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            # Run main application
            main.main()

            output = mock_stdout.getvalue()

    # Validation checks
    print("\n=== Interactive Test Scenario 1 ===\n")

    checks = [
        ("Todo created with ID 1" in output, "Create first todo"),
        ("Todo created with ID 2" in output, "Create second todo"),
        ("Todo created with ID 3" in output, "Create third todo"),
        ("Buy groceries" in output, "Display todo 1 title"),
        ("Write report" in output, "Display todo 2 title"),
        ("Call dentist" in output, "Display todo 3 title"),
        ("Todo 1 marked as complete" in output, "Mark todo complete"),
        ("complete" in output, "Display complete status"),
        ("Todo 2 updated" in output, "Update todo title"),
        ("Write quarterl" in output, "Display updated title (truncated to 14 chars)"),
        ("Todo 3 deleted" in output, "Delete todo"),
        ("Goodbye! All data will be lost." in output, "Exit message")
    ]

    all_passed = True
    for passed, description in checks:
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{status} {description}")
        if not passed:
            all_passed = False

    return all_passed

def test_scenario_2():
    """Test Scenario: Error handling (empty title, invalid ID)."""

    user_inputs = [
        "1",                    # Create new todo
        "",                     # Empty title
        "1",                    # Try again
        "Valid todo",           # Valid title
        "3",                    # Mark complete
        "999",                  # Non-existent ID
        "4",                    # Update
        "1",                    # Todo ID 1
        "",                     # Empty title
        "5",                    # Delete
        "999",                  # Non-existent ID
        "99",                   # Invalid command
        "6",                    # Help
        "7"                     # Exit
    ]

    with patch('sys.stdin', StringIO('\n'.join(user_inputs))):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            main.main()
            output = mock_stdout.getvalue()

    print("\n=== Interactive Test Scenario 2 (Error Handling) ===\n")

    checks = [
        ("Error: Todo title cannot be empty" in output, "Empty title error (create)"),
        ("Todo created with ID 1" in output, "Valid todo created after error"),
        ("Error: Todo with ID 999 not found" in output, "Non-existent ID error (mark complete)"),
        ("Error: Todo title cannot be empty" in output, "Empty title error (update)"),
        ("Error: Todo with ID 999 not found" in output, "Non-existent ID error (delete)"),
        ("Error: Unknown command '99'" in output, "Invalid command error"),
        (output.count("=== Todo Application ===") > 5, "Help re-displays menu")
    ]

    all_passed = True
    for passed, description in checks:
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{status} {description}")
        if not passed:
            all_passed = False

    return all_passed

def test_scenario_3():
    """Test Scenario: View empty list."""

    user_inputs = [
        "2",                    # View all (empty list)
        "7"                     # Exit
    ]

    with patch('sys.stdin', StringIO('\n'.join(user_inputs))):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            main.main()
            output = mock_stdout.getvalue()

    print("\n=== Interactive Test Scenario 3 (Empty List) ===\n")

    checks = [
        ("No todos found." in output, "Empty list message displayed")
    ]

    all_passed = True
    for passed, description in checks:
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{status} {description}")
        if not passed:
            all_passed = False

    return all_passed

def test_scenario_4():
    """Test Scenario: Case-insensitive commands."""

    user_inputs = [
        "HELP",                 # Uppercase help
        "help",                 # Lowercase help
        "EXIT"                  # Uppercase exit
    ]

    with patch('sys.stdin', StringIO('\n'.join(user_inputs))):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            main.main()
            output = mock_stdout.getvalue()

    print("\n=== Interactive Test Scenario 4 (Case-Insensitive) ===\n")

    # Help should redisplay menu, exit should show goodbye
    checks = [
        (output.count("=== Todo Application ===") >= 3, "HELP command works (uppercase)"),
        ("Goodbye! All data will be lost." in output, "EXIT command works (uppercase)")
    ]

    all_passed = True
    for passed, description in checks:
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{status} {description}")
        if not passed:
            all_passed = False

    return all_passed

def run_all_interactive_tests():
    """Run all interactive test scenarios."""
    print("\n" + "="*60)
    print("Phase I Console Todo App - Interactive Test Suite")
    print("="*60)

    results = []
    results.append(test_scenario_1())
    results.append(test_scenario_2())
    results.append(test_scenario_3())
    results.append(test_scenario_4())

    print("\n" + "="*60)
    if all(results):
        print("ALL INTERACTIVE TESTS PASSED!")
    else:
        print("SOME TESTS FAILED - See details above")
    print("="*60 + "\n")

    return all(results)

if __name__ == "__main__":
    success = run_all_interactive_tests()
    sys.exit(0 if success else 1)
