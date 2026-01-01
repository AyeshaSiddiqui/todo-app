# Tasks: Phase I Console Todo App

**Input**: Design documents from `/specs/1-phase-1-console-todo/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli-commands.md

**Tests**: Manual testing only (no automated test framework per constitution Phase I). Test scenarios documented in acceptance criteria.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

Per plan.md, this is a **single project** with flat module structure:
- **Source code**: `phase1-console/` directory at repository root
- **Manual tests**: `tests/manual/` directory
- **Documentation**: Repository root (README.md)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create phase1-console/ directory at repository root
- [x] T002 Create tests/manual/ directory for test scenarios
- [x] T003 Create README.md in repository root with project overview and setup instructions

**Checkpoint**: Directory structure ready

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 [P] Create todo_model.py in phase1-console/ with Todo dataclass (id, title, status, created) and STATUS_PENDING, STATUS_COMPLETE constants
- [x] T005 [P] Create todo_service.py in phase1-console/ with TodoService class stub (empty __init__ with self.todos = [] and self.next_id = 1)
- [x] T006 [P] Create cli_interface.py in phase1-console/ with display_menu() function that prints command menu
- [x] T007 Create main.py in phase1-console/ with entry point and basic command loop structure (menu display, input prompt, exit on '7')

**Checkpoint**: Foundation ready - all 4 modules exist with basic structure, user story implementation can now begin

---

## Phase 3: User Story 1 - Create and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new todos and view their todo list

**Independent Test**: Launch console app, create several todos, view list. Verify todos are displayed with IDs, titles, and status.

**Acceptance Scenarios**:
1. Create todo "Buy groceries" → confirmation with ID
2. Create 3 todos → view all → see all 3 with IDs, titles, status
3. Empty list → view all → "No todos found" message
4. Empty title → error message, todo not created

### Implementation for User Story 1

- [x] T008 [P] [US1] Implement TodoService.create(title: str) -> Todo in phase1-console/todo_service.py with title validation, ID assignment, todo creation, and return Todo object
- [x] T009 [P] [US1] Implement TodoService.list() -> List[Todo] in phase1-console/todo_service.py to return all todos from self.todos
- [x] T010 [US1] Implement display_todos(todos: List[Todo]) in phase1-console/cli_interface.py to format and print todo table (ID | Title | Status)
- [x] T011 [US1] Implement display_empty_message() in phase1-console/cli_interface.py to print "No todos found" message
- [x] T012 [US1] Implement prompt_for_title() -> str in phase1-console/cli_interface.py to get title input from user
- [x] T013 [US1] Add command '1' (create) handler in phase1-console/main.py: prompt for title, call TodoService.create(), display confirmation or error
- [x] T014 [US1] Add command '2' (list) handler in phase1-console/main.py: call TodoService.list(), display todos or empty message
- [x] T015 [US1] Add error handling in phase1-console/main.py for empty title (catch ValueError, display error message)

**Checkpoint**: At this point, User Story 1 is fully functional. Users can create todos and view their list. This is the MVP.

---

## Phase 4: User Story 2 - Mark Todos as Complete (Priority: P2)

**Goal**: Enable users to mark todos as complete to track progress

**Independent Test**: Create todos using P1 functionality, mark specific todo as complete by ID, view list to verify status changed.

**Acceptance Scenarios**:
1. Todo ID 1 pending → mark complete → status changes, confirmation shown
2. Multiple todos completed → view list → clearly see complete vs pending
3. Mark non-existent ID → error message "Todo not found"
4. Mark already complete todo → succeeds without side effects (idempotent)

### Implementation for User Story 2

- [x] T016 [US2] Implement TodoService.mark_complete(todo_id: int) -> None in phase1-console/todo_service.py to find todo by ID and set status to STATUS_COMPLETE (raise ValueError if not found)
- [x] T017 [US2] Implement prompt_for_id() -> int in phase1-console/cli_interface.py to get todo ID input from user
- [x] T018 [US2] Add command '3' (mark complete) handler in phase1-console/main.py: prompt for ID, call TodoService.mark_complete(), display confirmation or error

**Checkpoint**: At this point, User Stories 1 AND 2 are both functional. Users can create, view, and complete todos.

---

## Phase 5: User Story 3 - Update Todo Details (Priority: P3)

**Goal**: Enable users to update todo titles to correct mistakes or refine details

**Independent Test**: Create todos using P1 functionality, update specific todo title by ID, view list to verify title changed.

**Acceptance Scenarios**:
1. Todo ID 2 title "Buy milk" → update to "Buy almond milk" → title updated, confirmation shown
2. Update non-existent ID → error message "Todo not found"
3. Update with empty title → error message, todo unchanged
4. Update title → view list → updated title displayed correctly

### Implementation for User Story 3

- [x] T019 [US3] Implement TodoService.update(todo_id: int, new_title: str) -> None in phase1-console/todo_service.py to find todo by ID, validate new_title, update title (raise ValueError if not found or empty)
- [x] T020 [US3] Add command '4' (update) handler in phase1-console/main.py: prompt for ID and new title, call TodoService.update(), display confirmation or error

**Checkpoint**: At this point, User Stories 1, 2, AND 3 are functional. Users can create, view, complete, and update todos.

---

## Phase 6: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Enable users to delete todos to keep list clean and focused

**Independent Test**: Create todos using P1 functionality, delete specific todo by ID, view list to verify todo removed and IDs preserved.

**Acceptance Scenarios**:
1. Todo ID 3 exists → delete → removed from list, confirmation shown
2. Delete todo → view list → deleted todo no longer appears
3. Delete non-existent ID → error message "Todo not found"
4. 5 todos, delete ID 3 → view list → 4 remaining todos with original IDs preserved

### Implementation for User Story 4

- [x] T021 [US4] Implement TodoService.delete(todo_id: int) -> None in phase1-console/todo_service.py to find todo by ID and remove from self.todos list (raise ValueError if not found)
- [x] T022 [US4] Add command '5' (delete) handler in phase1-console/main.py: prompt for ID, call TodoService.delete(), display confirmation or error

**Checkpoint**: All 4 user stories are now functional. Full CRUD operations complete.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Refinements, help system, documentation, and final validation

- [x] T023 [P] Add command '6' (help) handler in phase1-console/main.py to call cli_interface.display_menu()
- [x] T024 [P] Add display_confirmation(message: str) in phase1-console/cli_interface.py for success messages
- [x] T025 [P] Add display_error(message: str) in phase1-console/cli_interface.py for error messages
- [x] T026 [P] Add case-insensitive command handling in phase1-console/main.py (convert input to lowercase or accept '1'/'create'/'CREATE')
- [x] T027 [P] Add graceful exit message in phase1-console/main.py for command '7' (display "Goodbye! All data will be lost." before exit)
- [x] T028 [P] Add type hints to all functions in phase1-console/todo_model.py, todo_service.py, cli_interface.py, main.py
- [x] T029 [P] Create tests/manual/test_scenarios.md with all 16 acceptance scenarios from spec.md mapped to manual test steps
- [x] T030 Update README.md with quickstart instructions, prerequisites (Python 3.13+), run command (python phase1-console/main.py), and Phase II notes

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User Story 1 (P1): Can start after Foundational - No dependencies on other stories
  - User Story 2 (P2): Can start after Foundational - Depends on US1 for TodoService.list() to verify status change
  - User Story 3 (P3): Can start after Foundational - Depends on US1 for TodoService.list() to verify title change
  - User Story 4 (P4): Can start after Foundational - Depends on US1 for TodoService.list() to verify deletion
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

**Strict Dependencies** (cannot implement in parallel):
- US2 depends on US1 (needs TodoService.list() to verify completion status)
- US3 depends on US1 (needs TodoService.list() to verify title update)
- US4 depends on US1 (needs TodoService.list() to verify deletion)

**Recommended Order**: US1 → US2 → US3 → US4 (sequential, as each builds on US1's list functionality)

**Alternative** (if TodoService.list() is implemented first): US1 can be parallelized with US2/US3/US4, but not recommended due to tight integration.

### Within Each User Story

- Foundational phase (T004-T007) must complete before any user story tasks
- Within user story phases:
  - Tasks marked [P] can run in parallel (different files)
  - Service layer tasks (T008-T009, T016, T019, T021) can run in parallel (different methods in same file)
  - CLI tasks (T010-T012, T017, T024-T025) can run in parallel (different functions in same file)
  - Main controller tasks (T013-T014, T018, T020, T022) must run after service+CLI tasks complete

### Parallel Opportunities

**Setup Phase** (all parallel):
- T001, T002, T003 (different directories/files)

**Foundational Phase** (all parallel after Setup):
- T004, T005, T006 (different files)
- T007 depends on T006 (needs display_menu function)

**User Story 1 Implementation** (some parallel):
- T008, T009 can run in parallel (different methods in todo_service.py)
- T010, T011, T012 can run in parallel (different functions in cli_interface.py)
- T013, T014, T015 must run after service+CLI tasks (needs TodoService and CLI functions)

**User Story 2 Implementation**:
- T016, T017 can run in parallel (service method + CLI function)
- T018 must run after T016, T017 complete

**User Story 3 Implementation**:
- T019, T020 can run sequentially (small scope, same flow as US2)

**User Story 4 Implementation**:
- T021, T022 can run sequentially (small scope, same flow as US2/US3)

**Polish Phase** (most parallel):
- T023, T024, T025, T026, T027, T028, T029, T030 can all run in parallel (different files or independent changes)

---

## Parallel Example: Foundational Phase

```bash
# Launch all foundational tasks together (after Setup completes):
Task T004: Create todo_model.py with Todo dataclass
Task T005: Create todo_service.py with TodoService class stub
Task T006: Create cli_interface.py with display_menu()
# Then after T004-T006 complete:
Task T007: Create main.py with command loop (needs display_menu from T006)
```

---

## Parallel Example: User Story 1

```bash
# Launch service layer tasks together:
Task T008: Implement TodoService.create()
Task T009: Implement TodoService.list()

# Launch CLI tasks together (can run in parallel with T008-T009):
Task T010: Implement display_todos()
Task T011: Implement display_empty_message()
Task T012: Implement prompt_for_title()

# After ALL above complete, launch controller tasks:
Task T013: Add create command handler
Task T014: Add list command handler
Task T015: Add error handling for empty title
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

**Phase 1 → Phase 2 → Phase 3 (US1) = Minimal Viable Product**

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T007)
3. Complete Phase 3: User Story 1 (T008-T015)
4. **STOP and VALIDATE**: Manual test all US1 acceptance scenarios
5. Demo MVP: Users can create todos and view their list

**Validation Checklist for MVP**:
- [ ] Can launch app with `python phase1-console/main.py`
- [ ] Can create todo with valid title → see confirmation
- [ ] Can view list of todos → see table with ID, Title, Status
- [ ] Empty list → see "No todos found"
- [ ] Empty title → see error message

### Incremental Delivery (Add Each Story)

**US1 (MVP) → US2 → US3 → US4 → Polish**

1. Deliver US1 (T001-T015) → **MVP DONE** → Test independently → Demo
2. Add US2 (T016-T018) → **MVP + Complete Feature** → Test independently → Demo
3. Add US3 (T019-T020) → **MVP + Complete + Update** → Test independently → Demo
4. Add US4 (T021-T022) → **Full CRUD** → Test independently → Demo
5. Add Polish (T023-T030) → **Production Ready** → Full validation → Final demo

Each increment delivers working functionality without breaking previous features.

### Parallel Team Strategy

With multiple developers (not recommended for this small project, but possible):

1. Team completes Setup (T001-T003) and Foundational (T004-T007) together
2. Once Foundational is done:
   - **Developer A**: User Story 1 (T008-T015) - HIGHEST PRIORITY (blocks others)
   - **Developer B**: Wait for US1 list functionality, then User Story 2 (T016-T018)
   - **Developer C**: Wait for US1 list functionality, then User Story 3 (T019-T020)
3. After US1-US3 complete:
   - **Developer D**: User Story 4 (T021-T022)
   - **Everyone**: Polish tasks in parallel (T023-T030)

**Reality**: This is a 300-500 LOC project best implemented by a single developer in 4-6 hours.

---

## Manual Testing

### Test Scenarios Document

All acceptance scenarios from spec.md should be documented in `tests/manual/test_scenarios.md` (Task T029).

**Test Plan Structure**:
- **User Story 1**: 4 scenarios (create with valid title, view multiple, view empty, empty title error)
- **User Story 2**: 4 scenarios (mark pending as complete, view status change, mark non-existent ID, idempotent mark complete)
- **User Story 3**: 4 scenarios (update title, update non-existent ID, update with empty title, view updated title)
- **User Story 4**: 4 scenarios (delete by ID, view after delete, delete non-existent ID, ID preservation after delete)

**Total**: 16 manual test scenarios

### Test Execution

**When to Test**:
- After completing each user story phase (checkpoint validation)
- After completing Polish phase (full regression)
- Before marking feature as "done"

**How to Test**:
1. Launch app: `python phase1-console/main.py`
2. Execute each acceptance scenario step-by-step
3. Record results (pass/fail)
4. Fix failures immediately
5. Re-test until all scenarios pass

**Test Report** (informal, not automated):
- Document pass/fail status for each scenario
- Note any edge cases discovered during testing
- Verify performance (operations complete in <1 second for 100 todos)

---

## Notes

- **[P] tasks** = different files or independent methods, no dependencies
- **[Story] label** maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Manual testing is acceptable per Phase I constitution constraints
- Commit after each task or logical group of related tasks
- Stop at any checkpoint to validate story independently
- All file paths are absolute starting from repository root
- phase1-console/ directory isolates Phase I code for future Phase II coexistence
- TodoService and Todo model are designed for Phase II reuse (no CLI dependencies)

---

## Task Validation Checklist

- [x] All tasks follow format: `- [ ] [ID] [P?] [Story?] Description with file path`
- [x] Setup phase tasks (T001-T003): No story labels, clear file paths
- [x] Foundational phase tasks (T004-T007): No story labels, creates all 4 modules
- [x] User Story 1 tasks (T008-T015): All have [US1] label, covers create + list
- [x] User Story 2 tasks (T016-T018): All have [US2] label, covers mark complete
- [x] User Story 3 tasks (T019-T020): All have [US3] label, covers update
- [x] User Story 4 tasks (T021-T022): All have [US4] label, covers delete
- [x] Polish phase tasks (T023-T030): No story labels, cross-cutting concerns
- [x] Dependencies documented: Foundational blocks all stories, US1 required for US2/US3/US4
- [x] Parallel opportunities identified: Marked with [P], grouped in examples
- [x] Independent test criteria: Each user story has checkpoint validation
- [x] MVP scope defined: Phase 1 + Phase 2 + Phase 3 (US1) = 15 tasks
- [x] Total task count: 30 tasks (reasonable for 300-500 LOC project)

**Format Compliance**: ✅ 100% (all 30 tasks follow required format)

**Traceability**: ✅ Complete (all spec requirements, entities, and commands mapped to tasks)

**Independence**: ✅ Validated (each user story can be tested independently after US1 list functionality)

---

## Success Criteria

Tasks are complete when:
- ✅ All 30 tasks checked off (T001-T030)
- ✅ All 15 functional requirements (FR-001 through FR-015) implemented
- ✅ All 16 acceptance scenarios from spec.md pass manual testing
- ✅ All 7 success criteria from spec.md met (SC-001 through SC-007)
- ✅ Code is modular, readable, type-hinted, and PEP 8 compliant
- ✅ Phase II extraction path is clear (TodoService and Todo model have no CLI dependencies)
- ✅ README.md provides setup and run instructions
- ✅ Application runs in fresh Python 3.13+ environment with zero external dependencies

**Estimated Completion Time**: 4-6 hours (AI-assisted implementation) + 2-3 hours (manual testing)

**Ready for**: Implementation via `/sp.implement` or manual execution of tasks in order
