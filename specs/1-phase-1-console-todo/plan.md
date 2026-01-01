# Implementation Plan: Phase I Console Todo App

**Branch**: `1-phase-1-console-todo` | **Date**: 2026-01-01 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/1-phase-1-console-todo/spec.md`

**Note**: This plan follows the constitution's Phase I constraints: Pure Python 3.13+, in-memory storage, standard library only, console interface.

## Summary

Build a console-based todo application using Python 3.13+ with in-memory storage that demonstrates clean architecture and separation of concerns. The application will support all CRUD operations (Create, Read, Update, Delete) plus marking todos as complete, all via a command-line interface. Core todo business logic will be decoupled from the CLI to enable reuse in Phase II (web application). No external dependencies, no persistence - data exists only during the application session.

**Technical Approach**: Single-responsibility module design with Todo domain model, TodoService for business logic, CLI interface for user interaction, and a main controller for command routing. All data stored in Python's built-in data structures (list/dict).

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (Python standard library only per constitution Phase I constraints)
**Storage**: In-memory using Python built-in data structures (list for collection, dict or dataclass for Todo objects)
**Testing**: Manual testing (no testing framework dependencies - acceptable per constitution Phase I)
**Target Platform**: Cross-platform (Windows, macOS, Linux) via Python standard library
**Project Type**: Single project (console application)
**Performance Goals**: <1 second operations for 100+ todos, <500ms startup
**Constraints**: Zero external dependencies, no file persistence, no database, Python standard library only
**Scale/Scope**: Single-user, single-session, 100-1000 todos capacity, ~300-500 lines of code

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase I Specific Constraints

**Python Version** (✅ PASS):
- Requirement: Python 3.9+ (Constitution), Python 3.13+ (Spec)
- Status: Spec uses Python 3.13+, exceeds constitution minimum
- Validation: Version check included in acceptance criteria

**Console Interface Only** (✅ PASS):
- Requirement: Terminal/stdin/stdout only, no GUI
- Status: Spec explicitly requires console interface (FR-009)
- Validation: All user interaction via CLI commands

**In-Memory Storage Only** (✅ PASS):
- Requirement: Built-in data structures (list, dict, classes), no persistence
- Status: Spec mandates in-memory only (FR-003, FR-012), persistence explicitly out of scope
- Validation: No file I/O, no database dependencies

**Standard Library Only** (✅ PASS):
- Requirement: No external dependencies, no pip packages
- Status: Spec explicitly forbids external dependencies (FR-010)
- Validation: Zero dependencies in requirements, runs in fresh Python environment

**Modularity for Phase II Reuse** (✅ PASS):
- Requirement: Core todo logic must be extractable for web application
- Status: Spec requires separation of core logic from CLI (SC-007), architecture uses service layer pattern
- Validation: TodoService contains phase-agnostic business logic

### Core Principles Compliance

**I. Incremental Evolution Without Breaking Changes** (✅ PASS):
- Phase I is standalone and will remain functional in all future phases
- Entry point: `main.py` for console application
- Phase II will create separate entry points for web interface

**II. Simplicity First, Scalability Later** (✅ PASS):
- Using simplest possible implementation: in-memory list, no abstractions
- YAGNI applied: No database, no ORM, no API layer
- **Note**: 4-component architecture (model, service, UI, controller) justified below under Complexity Tracking

**III. Clean, Modular, and Readable Code** (✅ PASS):
- Single-responsibility modules planned: model, service, CLI, controller
- Clear naming conventions to be applied
- Minimal comments (self-documenting code principle)

**IV. Clear Separation of Concerns** (✅ PASS):
- Business logic: TodoService (phase-agnostic)
- Presentation: cli_interface.py (CLI-specific)
- Data model: todo_model.py (domain entities)
- Controller: main.py (command routing)

**V. Architecture Designed for Long-Term Evolution** (✅ PASS):
- TodoService designed to be reusable in Phase II web backend
- No CLI-specific code in business logic
- Data model can evolve to SQLModel in Phase II
- Service layer interface stable across phases

**VI. Consistency Across Phases** (✅ PASS):
- Todo entity structure: id, title, status, created (consistent for all phases)
- Operations: create, read, update, delete, list (standard CRUD)
- Validation rules documented and will remain consistent
- CLI commands align with future API endpoint naming

### Quality Gates

**Code Quality** (✅ PASS):
- Python 3.13+ with type hints planned
- PEP 8 compliance required
- Linting to be configured

**Testing** (✅ PASS):
- Manual testing acceptable per constitution Phase I constraints
- Test scenarios documented in spec.md
- Manual test plan to be created in tests/manual/

**Documentation** (✅ PASS):
- README planned with setup and run instructions
- All commands to be documented in contracts/
- Architecture decisions recorded in plan.md

**Performance** (✅ PASS):
- Target: <1 second operations for 100+ todos (spec SC-004)
- Target: <500ms startup (spec Technical Context)
- In-memory storage ensures performance requirements easily met

**Security** (✅ PASS):
- Input validation for empty titles (FR-011)
- Error handling for invalid commands and IDs (FR-008)
- Limited attack surface (no network, no file system, no persistence)

### Gate Status: ✅ PASS

All Phase I constraints satisfied. All core principles aligned. Ready to proceed with Phase 0 research.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
phase1-console/
├── main.py              # Entry point and command router (controller)
├── todo_model.py        # Todo entity (dataclass with id, title, status, created)
├── todo_service.py      # Business logic layer (CRUD operations, validation)
└── cli_interface.py     # CLI presentation layer (menu, prompts, output formatting)

tests/
└── manual/
    └── test_scenarios.md  # Manual test plan covering all acceptance scenarios
```

**Structure Decision**: **Single project, flat module structure**

**Rationale**:
- **Flat over nested**: Phase I scope (~300-500 LOC) doesn't warrant deep nesting. Four modules in root are easier to navigate than `src/models/`, `src/services/`, etc.
- **Dedicated phase directory**: `phase1-console/` isolates Phase I code from future phases (Phase II will use `backend/`, `frontend/`). Satisfies constitution Principle I (phases coexist independently).
- **4-component architecture**: Justified in Complexity Tracking section below. While simple, this structure maps directly to classic MVC/service layer patterns and enables clean extraction for Phase II.
- **Manual testing**: Constitution allows manual testing for Phase I. `tests/manual/` documents test scenarios without requiring pytest/unittest dependencies.

**Module Responsibilities**:
- `main.py`: Command-line argument parsing, menu loop, command dispatch (thin controller)
- `todo_model.py`: Todo dataclass definition, constants (STATUS_PENDING, STATUS_COMPLETE)
- `todo_service.py`: Phase-agnostic business logic (create, read, update, delete, list, validate). **Reusable in Phase II**.
- `cli_interface.py`: User prompts, output formatting, CLI-specific presentation logic (not reusable in Phase II)

**Phase II Migration Path**:
- Core logic in `todo_service.py` and `todo_model.py` will be adapted for FastAPI backend
- `cli_interface.py` and `main.py` remain Phase I-specific (console interface preserved)
- New `backend/` and `frontend/` directories for web application

## Complexity Tracking

**Status**: ✅ No Constitution Violations

While Constitution Check shows all gates passing, we document the 4-component architecture decision here for transparency:

| Design Choice | Why Chosen | Simpler Alternative Considered |
|---------------|------------|-------------------------------|
| 4-component architecture (model, service, UI, controller) | - Separation of concerns required by Constitution Principle IV<br>- TodoService must be phase-agnostic for Phase II reuse (Constitution Principle V)<br>- Demonstrates clean architecture for reviewers (Spec SC-006)<br>- Minimal viable separation: cannot merge without violating principles | **3-component (merge controller into UI)**: Rejected because main.py command routing logic is distinct from cli_interface.py presentation logic. Merging creates mixed responsibilities.<br><br>**2-component (model + "everything else")**: Violates Constitution Principle IV (clear separation of concerns) and Principle V (architecture for evolution). Business logic would be tightly coupled to CLI.<br><br>**1-component (monolith)**: Violates all separation principles and makes Phase II reuse impossible. |

**YAGNI Validation**: Each component has a specific, non-overlapping responsibility that is required by either the constitution or spec requirements. No speculative abstractions added.

**Justification Summary**: This is the **minimum viable architecture** that satisfies:
1. Constitution Principle IV (separation of concerns)
2. Constitution Principle V (long-term evolution, Phase II reuse)
3. Spec Success Criterion SC-006 (code structure reviewability)
4. Spec Success Criterion SC-007 (core logic decoupled from CLI)

A simpler structure would violate constitutional requirements or block Phase II migration.

---

## Constitution Check (Post-Design)

*GATE: Final validation after all Phase 0-1 design decisions are made.*

### Re-Validation of Phase I Constraints

After completing research, data model, contracts, and structure design, we re-validate all constitutional requirements:

**Python 3.13+ (✅ PASS)**:
- Implementation will use Python 3.13+ with type hints
- No version-specific features that break backward compatibility to 3.9
- Standard library only (confirmed in research.md)

**Console Interface Only (✅ PASS)**:
- All I/O through stdin/stdout via cli_interface.py
- No GUI dependencies introduced in design
- CLI contracts documented in contracts/cli-commands.md

**In-Memory Storage Only (✅ PASS)**:
- Data structure: `List[Todo]` in TodoService (data-model.md)
- No file I/O in any module
- No database connections
- Data lifetime: session only (explicit exit warning planned)

**Standard Library Only (✅ PASS)**:
- Dataclass: Python 3.7+ standard library
- Datetime: Python standard library
- No external dependencies in any design artifact

**Modularity for Phase II Reuse (✅ PASS)**:
- TodoService is phase-agnostic (no CLI imports)
- TodoModel uses dataclass (easily converts to SQLModel)
- Validation rules documented for reuse in API layer
- CLI contracts map directly to future REST endpoints (contracts/cli-commands.md)

### Re-Validation of Core Principles

**I. Incremental Evolution Without Breaking Changes (✅ PASS)**:
- Phase I isolated in `phase1-console/` directory
- Independent entry point: `main.py`
- No shared dependencies with future phases (clean separation)

**II. Simplicity First, Scalability Later (✅ PASS)**:
- Research decisions all favor simplicity (research.md)
- No premature optimization (e.g., dict lookup vs list iteration)
- YAGNI applied (no features beyond spec requirements)

**III. Clean, Modular, and Readable Code (✅ PASS)**:
- 4 modules, each with single responsibility
- Clear naming conventions established (data-model.md, contracts/)
- Type hints planned for all public interfaces

**IV. Clear Separation of Concerns (✅ PASS)**:
- Model: todo_model.py (domain entities)
- Service: todo_service.py (business logic)
- View: cli_interface.py (presentation)
- Controller: main.py (routing)
- No cross-layer violations in design

**V. Architecture Designed for Long-Term Evolution (✅ PASS)**:
- TodoService designed for API reuse (Phase II)
- Data model compatible with SQLModel migration (Phase II)
- CLI contracts documented for REST API mapping (contracts/cli-commands.md)
- No architectural debt identified

**VI. Consistency Across Phases (✅ PASS)**:
- Todo entity structure documented for all phases (data-model.md)
- Operations (CRUD) standardized (contracts/cli-commands.md)
- Validation rules consistent and documented
- Error handling patterns established

### Quality Gates (Post-Design)

**Documentation Completeness (✅ PASS)**:
- ✅ research.md: All 6 key decisions documented with alternatives
- ✅ data-model.md: Entity, validation, state transitions, business rules defined
- ✅ contracts/cli-commands.md: All 8 commands fully specified
- ✅ quickstart.md: Setup, usage, troubleshooting documented
- ✅ plan.md: Structure, decisions, complexity tracking complete

**Architectural Consistency (✅ PASS)**:
- All artifacts reference each other correctly
- No contradictions between spec.md, plan.md, and detail docs
- Traceability: spec requirements → plan decisions → contracts → data model

**Testability (✅ PASS)**:
- Acceptance scenarios from spec.md map to CLI commands
- Manual test plan structure planned (tests/manual/test_scenarios.md)
- TodoService isolated for unit testing (Phase II)

**Phase II Readiness (✅ PASS)**:
- Service layer extractable without modification
- Data model convertible to SQLModel
- CLI contracts map to REST API
- Migration notes documented in all artifacts

### ADR (Architecture Decision Record) Assessment

**Question**: Does this design include architecturally significant decisions that warrant ADR documentation?

**Analysis**:
- **Decision**: 4-component architecture (model, service, UI, controller)
  - **Impact**: Long-term (influences Phase II)
  - **Alternatives**: Yes (3-component, 2-component, 1-component considered)
  - **Cross-cutting**: Yes (affects all modules)
  - **Verdict**: Could warrant ADR, but...

**Conclusion**: ❌ **No ADR Required**

**Rationale**:
1. This is Phase I (console app only) - architectural significance is limited to this phase
2. Decision is fully documented in plan.md Complexity Tracking section
3. Constitution mandates this architecture (Principles IV & V) - not a discretionary choice
4. Phase II will require new architectural decisions (e.g., database choice, API design) - those will warrant ADRs

**ADR Policy for Phase I**: Skip ADRs unless user explicitly requests one for educational purposes. Save ADRs for Phase II+ where architectural decisions have distributed systems implications.

### Final Gate Status: ✅ **PASS - READY FOR TASK GENERATION**

All constitutional constraints satisfied. All core principles aligned. All design artifacts complete and consistent. No violations. No architectural debt. Ready to proceed with `/sp.tasks` command.

---

## Next Steps

### Immediate Action
Run the `/sp.tasks` command to generate the implementation task list.

### What `/sp.tasks` Will Produce
The tasks.md file will contain:
- **Ordered implementation tasks** (task-001, task-002, etc.)
- **Acceptance tests** for each task (given/when/then scenarios)
- **File-level changes** (create todo_model.py, implement TodoService.create(), etc.)
- **Dependencies** between tasks (e.g., model before service, service before CLI)
- **Validation checkpoints** (manual test scenarios)

### Expected Task Breakdown (~8-12 tasks)
1. **Setup**: Create project structure, main.py entry point
2. **Model**: Implement todo_model.py (dataclass, constants)
3. **Service Core**: Implement TodoService (create, read, list)
4. **Service CRUD**: Implement update, delete operations
5. **Service Complete**: Implement mark as complete operation
6. **CLI Interface**: Implement cli_interface.py (menu, prompts, output)
7. **Controller**: Implement main.py command routing
8. **Integration**: Connect all components, end-to-end testing
9. **Validation**: Manual testing against all acceptance scenarios
10. **Documentation**: Update README, prepare for Phase II

### Estimated Scope
- **Implementation Time**: 4-6 hours (AI-assisted development)
- **Testing Time**: 2-3 hours (manual testing of all scenarios)
- **Lines of Code**: 300-500 LOC (estimated from similar projects)
- **Complexity**: Low-Medium (well-defined requirements, simple architecture)

### Success Criteria for Task Completion
Per constitution and spec, tasks are complete when:
- ✅ All functional requirements (FR-001 through FR-015) implemented
- ✅ All acceptance scenarios from spec.md pass manual testing
- ✅ All quality gates from constitution pass
- ✅ Code is modular, readable, and documented
- ✅ Phase II extraction path is clear and documented

### Command to Run Next
```
/sp.tasks
```

**Note**: Do not manually create tasks.md. The `/sp.tasks` command will generate it from the plan, data model, contracts, and spec.
