"""Debug test to see what's happening with the update."""

import sys
from io import StringIO
from unittest.mock import patch
import main

user_inputs = [
    "1",                    # Create new todo
    "Buy groceries",        # Title
    "1",                    # Create another
    "Write report",         # Title
    "2",                    # View all todos
    "4",                    # Update todo
    "2",                    # Todo ID 2
    "Write quarterly report",  # New title
    "2",                    # View all (verify update)
    "7"                     # Exit
]

with patch('sys.stdin', StringIO('\n'.join(user_inputs))):
    with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
        main.main()
        output = mock_stdout.getvalue()

print(output)
print("\n" + "="*60)
print("Checking for 'Write quarterly report'...")
print(f"Found: {'Write quarterly report' in output}")
