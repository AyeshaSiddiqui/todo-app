# Phase 0 Research: Design Decisions

**Feature**: Phase I Console Todo App
**Branch**: `1-phase-1-console-todo`
**Date**: 2026-01-01
**Phase**: 0 (Options Research & Selection)

This document captures key design decisions made during Phase 0 research for the console todo application. Each decision documents the chosen approach, rationale, alternatives considered, and trade-offs.

---

## Decision 1: Python Data Structure for Todo Storage

### Chosen Approach
**List of dataclass objects** (`List[Todo]` where `Todo` is a dataclass)

### Rationale
- Dataclasses provide structured access with type hints (`todo.id`, `todo.title`, `todo.status`)
- Native Python 3.7+ feature (no external dependency)
- Clear schema definition in code (self-documenting)
- Minimal boilerplate compared to regular classes
- List provides simple iteration and indexing for in-memory operations
- Type hints enable IDE autocomplete and static analysis

### Alternatives Considered

**1. List of dictionaries** (`List[Dict[str, Any]]`)
- **Pros**: Maximum flexibility, no schema definition needed, JSON-like structure
- **Cons**: No type safety, error-prone key access (`todo['titel']` typo fails at runtime), less readable
- **Why rejected**: Lacks type safety and structure; dataclass provides better developer experience with minimal overhead

**2. Dictionary with ID as key** (`Dict[int, Todo]`)
- **Pros**: O(1) lookup by ID, natural key-value pairing
- **Cons**: More complex iteration for list operations, adds unnecessary optimization for <1000 items
- **Why rejected**: Premature optimization (violates YAGNI); list iteration is fast enough for Phase I scope

**3. Custom class with methods**
- **Pros**: Full OOP encapsulation, can add validation methods to Todo
- **Cons**: More boilerplate than dataclass, overkill for simple data holder
- **Why rejected**: Dataclass provides 80% of benefits with 20% of code; validation belongs in service layer per separation of concerns

### Trade-offs
- **Chosen trade-off**: Slight memory overhead from dataclass metadata vs. performance benefit from structured access
- **Accepted limitation**: Linear O(n) search for ID lookups (acceptable for <1000 items per spec)
- **Future-proofing**: Dataclass structure can be easily converted to SQLModel in Phase II

---

## Decision 2: Todo ID Generation Strategy

### Chosen Approach
**Auto-incrementing integer counter** (global variable tracking next ID)

### Rationale
- Simplest possible implementation for in-memory storage
- Deterministic and predictable (IDs are sequential: 1, 2, 3, ...)
- No external dependencies (no uuid module needed)
- User-friendly (short numeric IDs easy to type in CLI)
- Monotonically increasing (never conflicts)

### Alternatives Considered

**1. UUID (universally unique identifier)**
- **Pros**: Globally unique, no collision risk, Phase II/III ready (distributed systems)
- **Cons**: Long strings (36 characters), poor CLI UX ("mark todo c4e3f1a7-2b8d-4c5e-9f0e-3d7a6b2c8e1f complete"), overkill for single-session single-user app
- **Why rejected**: Violates YAGNI and Principle II (Simplicity First); Phase I doesn't need global uniqueness

**2. Hash of title + timestamp**
- **Pros**: Deterministic based on content, no state tracking needed
- **Cons**: Complex implementation, collision risk, unintuitive IDs, still long strings
- **Why rejected**: Over-engineered for Phase I requirements

**3. Index position in list**
- **Pros**: Zero overhead, no state tracking
- **Cons**: IDs change when items are deleted (breaks user expectations), confusing UX
- **Why rejected**: Violates spec requirement for "unique numeric ID" that persists across operations

### Trade-offs
- **Chosen trade-off**: IDs not reusable after deletion (ID 5 is never reused even if deleted) vs. simplicity
- **Accepted limitation**: Integer overflow risk (at ~2 billion todos) - acceptable for Phase I scope
- **Future-proofing**: Counter approach works in Phase II with database auto-increment columns

---

## Decision 3: Status Representation

### Chosen Approach
**String constants** (`STATUS_PENDING = "pending"`, `STATUS_COMPLETE = "complete"`)

### Rationale
- Human-readable in output and debugging
- Simple equality checks (`todo.status == STATUS_PENDING`)
- Easy to extend with additional statuses in future (e.g., "archived", "in-progress")
- No dependency on Python 3.4+ Enum (though available, strings are simpler)
- Aligns with spec terminology (spec uses "pending" and "complete")

### Alternatives Considered

**1. Boolean flag** (`is_complete: bool`)
- **Pros**: Most memory-efficient, simple True/False logic
- **Cons**: Limits future extensibility (can't add third state like "in-progress"), less readable in output
- **Why rejected**: Violates long-term evolution principle (Principle V); adding states requires refactoring

**2. Enum class** (`class Status(Enum): PENDING = 1, COMPLETE = 2`)
- **Pros**: Type-safe, IDE autocomplete, prevents invalid values
- **Cons**: Adds complexity, requires `.value` or `.name` for display, overkill for two states
- **Why rejected**: Over-engineered for Phase I; string constants provide sufficient safety with constants defined in one place

**3. Integer codes** (`0 = pending, 1 = complete`)
- **Pros**: Minimal memory, fast comparison
- **Cons**: Obscure meaning (requires lookup), poor debugging experience
- **Why rejected**: Sacrifices readability for negligible performance gain

### Trade-offs
- **Chosen trade-off**: No compile-time enforcement of valid status values vs. simplicity and readability
- **Accepted limitation**: Typos in status assignment possible (mitigated by using constants exclusively)
- **Future-proofing**: String approach supports additional statuses in Phase II+ (e.g., priorities, categories)

---

## Decision 4: Command Interface Design

### Chosen Approach
**Menu-driven loop** (display options, read user input, dispatch command)

### Rationale
- Intuitive for non-technical users (clear numbered menu)
- Self-documenting (user sees all available commands on screen)
- Easy to implement with simple while loop and input parsing
- Supports both numbered commands (1, 2, 3) and text commands ("create", "list", "exit")
- Aligns with console app conventions

### Alternatives Considered

**1. CLI arguments** (e.g., `python main.py create "Buy milk"`)
- **Pros**: Scriptable, composable with shell commands, no interactive loop needed
- **Cons**: Poor UX for multiple operations (must restart script each time), harder to discover commands
- **Why rejected**: Spec implies interactive session (SC-001: "within 5 seconds" suggests ongoing interaction)

**2. REPL-style prompt** (continuous `> ` prompt waiting for commands)
- **Pros**: Feels like shell, compact interface
- **Cons**: Less discoverable (no menu), requires `help` command to learn syntax
- **Why rejected**: Menu-driven approach better for reviewers evaluating usability (SC-002: "first attempt")

**3. Subcommand parser** (using argparse for `add`, `list`, `update` subcommands)
- **Pros**: Structured parsing, built-in help, extensible
- **Cons**: More complex implementation, still requires exit/restart between commands if CLI-arg style
- **Why rejected**: Over-engineered for Phase I; menu loop achieves same functionality with less code

### Trade-offs
- **Chosen trade-off**: Slightly verbose (reprints menu each loop) vs. discoverability and ease of use
- **Accepted limitation**: Not scriptable from shell (requires interactive input)
- **Future-proofing**: Menu logic isolated in cli_interface.py (won't be reused in Phase II API)

---

## Decision 5: Error Handling Strategy

### Chosen Approach
**Try-except blocks with user-friendly error messages** (catch exceptions, display clear message, continue loop)

### Rationale
- Application must never crash (spec NFR: reliability)
- Errors must be actionable (spec FR-008: "clear error messages")
- Graceful degradation (invalid input doesn't terminate session)
- Standard Python exception handling (no external library needed)
- User remains in control (can retry after error)

### Alternatives Considered

**1. Return error codes** (functions return `(success, value_or_error)` tuples)
- **Pros**: Explicit error handling, no exceptions, functional style
- **Cons**: Verbose, easy to ignore errors, doesn't leverage Python idioms
- **Why rejected**: Exceptions are Pythonic; try-except more readable for this use case

**2. Assertion-based validation** (`assert title.strip(), "Title cannot be empty"`)
- **Pros**: Concise, fails fast during development
- **Cons**: Can be disabled with `python -O`, not user-friendly error messages
- **Why rejected**: Assertions for development, not production input validation (Python best practice)

**3. Logging errors and failing silently**
- **Pros**: Application never shows errors to user
- **Cons**: Confusing UX (operation fails with no feedback), violates spec FR-008
- **Why rejected**: Spec explicitly requires clear error messages for invalid operations

### Trade-offs
- **Chosen trade-off**: More try-except blocks in code vs. user experience and reliability
- **Accepted limitation**: Error messages in English only (no i18n for Phase I)
- **Future-proofing**: Error handling patterns carry forward to Phase II API (HTTP status codes + JSON errors)

---

## Decision 6: Testing Approach

### Chosen Approach
**Manual testing with documented test scenarios** (no pytest, no unittest)

### Rationale
- Explicitly allowed by constitution for Phase I
- Small codebase (~300-500 LOC) makes manual testing viable
- Test scenarios already documented in spec.md acceptance criteria
- Zero testing dependencies aligns with "standard library only" constraint
- Focus development time on clean code structure over test infrastructure

### Alternatives Considered

**1. Unittest framework** (Python standard library)
- **Pros**: Automated regression testing, still standard library
- **Cons**: Adds complexity, requires test code (~200 extra LOC), setup/teardown logic
- **Why rejected**: Constitution explicitly allows manual testing for Phase I; automated testing deferred to Phase II

**2. Pytest framework** (third-party)
- **Pros**: Industry standard, excellent DX, fixtures, parametrization
- **Cons**: External dependency (violates core constraint), overkill for Phase I
- **Why rejected**: Violates "standard library only" requirement

**3. Doctest** (inline tests in docstrings)
- **Pros**: Documentation and tests combined, standard library
- **Cons**: Limited assertion capabilities, clutters code, hard to maintain complex scenarios
- **Why rejected**: Spec has detailed acceptance scenarios that don't fit doctest model

### Trade-offs
- **Chosen trade-off**: No automated regression suite vs. faster development and zero dependencies
- **Accepted limitation**: Manual testing required before each commit (discipline-dependent)
- **Future-proofing**: Phase II will introduce pytest; service layer designed to be unit-testable

---

## Summary of Key Architectural Decisions

| Aspect | Decision | Primary Rationale |
|--------|----------|------------------|
| **Storage** | List of dataclasses | Type safety + simplicity |
| **IDs** | Auto-increment integer | User-friendly + YAGNI |
| **Status** | String constants | Readability + extensibility |
| **Interface** | Menu-driven loop | Discoverability + UX |
| **Errors** | Try-except with messages | Reliability + spec compliance |
| **Testing** | Manual with documented scenarios | Constitution allowance + no dependencies |

All decisions align with:
- Constitution Principle II (Simplicity First, Scalability Later)
- Constitution Phase I constraints (Python standard library only, in-memory)
- Spec requirements (console interface, clear errors, user-friendly)

**Next Phase**: Phase 1 (detailed data model and interface contracts)
