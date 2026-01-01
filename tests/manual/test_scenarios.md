# Manual Test Scenarios: Phase I Console Todo App

**Feature**: Phase I Console Todo App
**Test Type**: Manual testing (no automated framework)
**Purpose**: Validate all acceptance scenarios from spec.md

## Test Environment Setup

**Prerequisites**:
- Python 3.13+ installed
- Terminal/console access
- Application at: `phase1-console/main.py`

**Launch Command**:
```bash
python phase1-console/main.py
```

## User Story 1 - Create and View Todos (Priority: P1)

### Test Scenario 1.1: Create todo with valid title

**Steps**:
1. Launch application
2. Select option `1` (Create new todo)
3. Enter title: "Buy groceries"
4. Observe output

**Expected Result**:
- Confirmation message: "✓ Todo created with ID 1"
- No errors displayed

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 1.2: View multiple todos

**Steps**:
1. Create todo: "Buy groceries" (ID 1)
2. Create todo: "Write report" (ID 2)
3. Create todo: "Call dentist" (ID 3)
4. Select option `2` (View all todos)
5. Observe output

**Expected Result**:
- Table displayed with 3 rows
- Each row shows: ID, Title, Status (pending)
- Format:
  ```
  ID | Title          | Status
  ---|----------------|----------
  1  | Buy groceries  | pending
  2  | Write report   | pending
  3  | Call dentist   | pending
  ```

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 1.3: View empty list

**Steps**:
1. Launch fresh application (no todos created)
2. Select option `2` (View all todos)
3. Observe output

**Expected Result**:
- Message displayed: "No todos found."
- No table or error shown

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 1.4: Create todo with empty title

**Steps**:
1. Launch application
2. Select option `1` (Create new todo)
3. Enter empty title: "" (just press Enter)
4. Observe output

**Expected Result**:
- Error message: "✗ Error: Todo title cannot be empty"
- Todo NOT created
- Application returns to menu

**Status**: [ ] Pass [ ] Fail

---

## User Story 2 - Mark Todos as Complete (Priority: P2)

### Test Scenario 2.1: Mark pending todo as complete

**Steps**:
1. Create todo: "Buy groceries" (ID 1, status: pending)
2. Select option `3` (Mark todo as complete)
3. Enter todo ID: `1`
4. Observe output

**Expected Result**:
- Confirmation message: "✓ Todo 1 marked as complete"
- No errors displayed

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 2.2: View list with completed and pending todos

**Steps**:
1. Create todo: "Buy groceries" (ID 1)
2. Create todo: "Write report" (ID 2)
3. Create todo: "Call dentist" (ID 3)
4. Mark todo ID 1 as complete
5. Mark todo ID 3 as complete
6. Select option `2` (View all todos)
7. Observe output

**Expected Result**:
- Table shows 3 todos
- Todo 1 status: "complete"
- Todo 2 status: "pending"
- Todo 3 status: "complete"
- Clear visual distinction between statuses

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 2.3: Mark non-existent todo ID

**Steps**:
1. Create todo: "Buy groceries" (ID 1)
2. Select option `3` (Mark todo as complete)
3. Enter todo ID: `999` (non-existent)
4. Observe output

**Expected Result**:
- Error message: "✗ Error: Todo with ID 999 not found"
- Application returns to menu

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 2.4: Mark already complete todo (idempotent)

**Steps**:
1. Create todo: "Buy groceries" (ID 1)
2. Mark todo ID 1 as complete
3. Mark todo ID 1 as complete again
4. Observe output

**Expected Result**:
- First mark: "✓ Todo 1 marked as complete"
- Second mark: "✓ Todo 1 marked as complete" (no error)
- Todo remains complete (idempotent operation)

**Status**: [ ] Pass [ ] Fail

---

## User Story 3 - Update Todo Details (Priority: P3)

### Test Scenario 3.1: Update todo title

**Steps**:
1. Create todo: "Buy milk" (ID 1)
2. Select option `4` (Update todo title)
3. Enter todo ID: `1`
4. Enter new title: "Buy almond milk"
5. Select option `2` (View all todos)
6. Observe output

**Expected Result**:
- Confirmation message: "✓ Todo 1 updated"
- List shows todo 1 with title "Buy almond milk"

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 3.2: Update non-existent todo ID

**Steps**:
1. Create todo: "Buy milk" (ID 1)
2. Select option `4` (Update todo title)
3. Enter todo ID: `999` (non-existent)
4. Enter new title: "Buy almond milk"
5. Observe output

**Expected Result**:
- Error message: "✗ Error: Todo with ID 999 not found"
- Application returns to menu

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 3.3: Update with empty title

**Steps**:
1. Create todo: "Buy milk" (ID 1)
2. Select option `4` (Update todo title)
3. Enter todo ID: `1`
4. Enter empty title: "" (just press Enter)
5. Observe output

**Expected Result**:
- Error message: "✗ Error: Todo title cannot be empty"
- Todo title remains unchanged ("Buy milk")

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 3.4: View updated title in list

**Steps**:
1. Create todo: "Original title" (ID 1)
2. Update todo ID 1 to: "Updated title"
3. Select option `2` (View all todos)
4. Observe output

**Expected Result**:
- List shows todo 1 with title "Updated title"
- Original title "Original title" no longer appears

**Status**: [ ] Pass [ ] Fail

---

## User Story 4 - Delete Todos (Priority: P4)

### Test Scenario 4.1: Delete existing todo

**Steps**:
1. Create todo: "Buy groceries" (ID 1)
2. Create todo: "Write report" (ID 2)
3. Create todo: "Call dentist" (ID 3)
4. Select option `5` (Delete todo)
5. Enter todo ID: `3`
6. Observe output

**Expected Result**:
- Confirmation message: "✓ Todo 3 deleted"
- Application returns to menu

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 4.2: View list after deletion

**Steps**:
1. Create todo: "Buy groceries" (ID 1)
2. Create todo: "Write report" (ID 2)
3. Create todo: "Call dentist" (ID 3)
4. Delete todo ID 3
5. Select option `2` (View all todos)
6. Observe output

**Expected Result**:
- List shows only 2 todos (ID 1 and ID 2)
- Todo ID 3 ("Call dentist") no longer appears

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 4.3: Delete non-existent todo ID

**Steps**:
1. Create todo: "Buy groceries" (ID 1)
2. Select option `5` (Delete todo)
3. Enter todo ID: `999` (non-existent)
4. Observe output

**Expected Result**:
- Error message: "✗ Error: Todo with ID 999 not found"
- Application returns to menu

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario 4.4: ID preservation after deletion

**Steps**:
1. Create 5 todos (IDs: 1, 2, 3, 4, 5)
2. Delete todo ID 3
3. Select option `2` (View all todos)
4. Observe todo IDs

**Expected Result**:
- List shows 4 todos
- IDs present: 1, 2, 4, 5
- ID 3 is missing (not renumbered)
- Original IDs preserved (no ID reassignment)

**Status**: [ ] Pass [ ] Fail

---

## Additional Test Scenarios

### Test Scenario A1: Help command

**Steps**:
1. Launch application
2. Select option `6` (Help)
3. Observe output

**Expected Result**:
- Menu is re-displayed
- All 7 options shown

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario A2: Case-insensitive commands

**Steps**:
1. Launch application
2. Type command: `HELP` (uppercase)
3. Observe output

**Expected Result**:
- Help menu displayed (command recognized)
- No error for uppercase input

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario A3: Exit with data loss warning

**Steps**:
1. Create todo: "Test todo" (ID 1)
2. Select option `7` (Exit)
3. Observe output

**Expected Result**:
- Message displayed: "Goodbye! All data will be lost."
- Application exits cleanly

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario A4: Invalid command handling

**Steps**:
1. Launch application
2. Enter invalid command: `99`
3. Observe output

**Expected Result**:
- Error message: "✗ Error: Unknown command '99'. Please enter 1-7 or type 'help'."
- Application returns to menu (doesn't crash)

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario A5: Long title handling

**Steps**:
1. Launch application
2. Create todo with very long title (500+ characters)
3. Select option `2` (View all todos)
4. Observe output

**Expected Result**:
- Todo is created successfully
- Title is displayed (may be truncated in table for formatting)
- No errors or crashes

**Status**: [ ] Pass [ ] Fail

---

### Test Scenario A6: Special characters in title

**Steps**:
1. Launch application
2. Create todo with title: "Task #1: Review @mentions & <tags>"
3. Select option `2` (View all todos)
4. Observe output

**Expected Result**:
- Todo created successfully
- Special characters displayed correctly
- No encoding errors

**Status**: [ ] Pass [ ] Fail

---

## Test Summary

**Total Scenarios**: 20
**Passed**: ___
**Failed**: ___
**Pass Rate**: ___%

**Tester**: _______________
**Date**: _______________
**Python Version**: _______________
**OS**: _______________

## Notes

(Add any additional observations, bugs found, or recommendations here)
