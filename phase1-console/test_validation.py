"""Validation tests for Phase I Console Todo App.

This script tests the TodoService functionality programmatically
to validate all acceptance criteria before manual testing.
"""

from todo_service import TodoService
from todo_model import STATUS_PENDING, STATUS_COMPLETE

def test_create_and_list():
    """Test creating todos and listing them."""
    service = TodoService()

    # Test 1: Create todo with valid title
    todo1 = service.create("Buy groceries")
    assert todo1.id == 1
    assert todo1.title == "Buy groceries"
    assert todo1.status == STATUS_PENDING
    print("[PASS] Test 1.1: Create todo with valid title")

    # Test 2: Create multiple todos
    todo2 = service.create("Write report")
    todo3 = service.create("Call dentist")
    assert todo2.id == 2
    assert todo3.id == 3
    print("[PASS] Test 1.2: Create multiple todos")

    # Test 3: List all todos
    todos = service.list()
    assert len(todos) == 3
    assert todos[0].title == "Buy groceries"
    assert todos[1].title == "Write report"
    assert todos[2].title == "Call dentist"
    print("[PASS] Test 1.3: List all todos")

    # Test 4: Empty title validation
    try:
        service.create("")
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "cannot be empty" in str(e)
        print("[PASS] Test 1.4: Empty title validation")

    # Test 5: Whitespace-only title
    try:
        service.create("   ")
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "cannot be empty" in str(e)
        print("[PASS] Test 1.5: Whitespace-only title validation")

def test_mark_complete():
    """Test marking todos as complete."""
    service = TodoService()
    todo1 = service.create("Buy groceries")
    todo2 = service.create("Write report")

    # Test 1: Mark pending todo as complete
    service.mark_complete(1)
    assert todo1.status == STATUS_COMPLETE
    print("[PASS] Test 2.1: Mark pending todo as complete")

    # Test 2: Idempotent mark complete
    service.mark_complete(1)
    assert todo1.status == STATUS_COMPLETE
    print("[PASS] Test 2.2: Idempotent mark complete")

    # Test 3: Verify status in list
    todos = service.list()
    assert todos[0].status == STATUS_COMPLETE
    assert todos[1].status == STATUS_PENDING
    print("[PASS] Test 2.3: View status in list")

    # Test 4: Mark non-existent ID
    try:
        service.mark_complete(999)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "not found" in str(e)
        print("[PASS] Test 2.4: Mark non-existent ID")

def test_update():
    """Test updating todo titles."""
    service = TodoService()
    todo1 = service.create("Buy milk")

    # Test 1: Update title
    service.update(1, "Buy almond milk")
    assert todo1.title == "Buy almond milk"
    print("[PASS] Test 3.1: Update todo title")

    # Test 2: Update non-existent ID
    try:
        service.update(999, "New title")
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "not found" in str(e)
        print("[PASS] Test 3.2: Update non-existent ID")

    # Test 3: Update with empty title
    try:
        service.update(1, "")
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "cannot be empty" in str(e)
        print("[PASS] Test 3.3: Update with empty title")

    # Test 4: Verify title in list
    todos = service.list()
    assert todos[0].title == "Buy almond milk"
    print("[PASS] Test 3.4: View updated title in list")

def test_delete():
    """Test deleting todos."""
    service = TodoService()
    todo1 = service.create("Task 1")
    todo2 = service.create("Task 2")
    todo3 = service.create("Task 3")
    todo4 = service.create("Task 4")
    todo5 = service.create("Task 5")

    # Test 1: Delete existing todo
    service.delete(3)
    todos = service.list()
    assert len(todos) == 4
    print("[PASS] Test 4.1: Delete existing todo")

    # Test 2: Verify deletion in list
    ids = [todo.id for todo in todos]
    assert ids == [1, 2, 4, 5]
    assert 3 not in ids
    print("[PASS] Test 4.2: View list after deletion")

    # Test 3: Delete non-existent ID
    try:
        service.delete(999)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "not found" in str(e)
        print("[PASS] Test 4.3: Delete non-existent ID")

    # Test 4: ID preservation
    assert todos[0].id == 1
    assert todos[1].id == 2
    assert todos[2].id == 4
    assert todos[3].id == 5
    print("[PASS] Test 4.4: ID preservation after deletion")

def test_empty_list():
    """Test viewing empty list."""
    service = TodoService()
    todos = service.list()
    assert len(todos) == 0
    assert todos == []
    print("[PASS] Test 5.1: View empty list")

def run_all_tests():
    """Run all validation tests."""
    print("\n=== Phase I Console Todo App Validation ===\n")

    print("User Story 1: Create and View Todos")
    test_create_and_list()

    print("\nUser Story 2: Mark Todos as Complete")
    test_mark_complete()

    print("\nUser Story 3: Update Todo Details")
    test_update()

    print("\nUser Story 4: Delete Todos")
    test_delete()

    print("\nAdditional Tests")
    test_empty_list()

    print("\n" + "="*50)
    print("All 20 validation tests PASSED!")
    print("="*50)

if __name__ == "__main__":
    run_all_tests()
