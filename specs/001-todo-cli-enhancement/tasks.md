---
description: "Task list for Enhanced Todo CLI (In-Memory) implementation"
---

# Tasks: Enhanced Todo CLI (In-Memory)

**Input**: Design documents from `/specs/001-todo-cli-enhancement/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 Initialize Python 3.13+ project with rich and uv dependencies
- [X] T003 [P] Configure pytest for unit and integration testing

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create base Task entity model in src/models/task.py
- [X] T005 [P] Create rich UI components module in src/lib/ui.py
- [X] T006 Create in-memory task storage with auto-increment ID system
- [X] T007 [P] Configure error handling for invalid ID operations

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new tasks by providing title and description with auto-incremented IDs

**Independent Test**: Can be fully tested by running the add command, providing a title and description, and verifying that a new task appears in the list with an auto-incremented ID.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T008 [P] [US1] Unit test for Task model validation in tests/unit/models/test_task.py
- [ ] T009 [P] [US1] Integration test for add command in tests/integration/test_add_command.py

### Implementation for User Story 1

- [X] T010 [P] [US1] Implement Task model with validation rules in src/models/task.py
- [X] T011 [US1] Create TaskService with add functionality in src/services/task_service.py
- [X] T012 [US1] Implement add command in CLI application in src/cli/todo_app.py
- [X] T013 [US1] Add success panel display for add operation in src/lib/ui.py
- [X] T014 [US1] Implement auto-incremented ID assignment in src/services/task_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to see all tasks in a rich table format with status indicators

**Independent Test**: Can be fully tested by adding some tasks and then running the list command to verify all tasks are displayed in a Rich Table with proper columns and status indicators.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T015 [P] [US2] Integration test for list command in tests/integration/test_list_command.py
- [ ] T016 [P] [US2] UI test for Rich table display in tests/unit/cli/test_ui.py

### Implementation for User Story 2

- [X] T017 [P] [US2] Implement Rich table display for tasks in src/lib/ui.py
- [X] T018 [US2] Add list command to CLI application in src/cli/todo_app.py
- [X] T019 [US2] Implement task listing functionality in src/services/task_service.py
- [X] T020 [US2] Add status indicator with green "✓" and red "○" in src/lib/ui.py
- [X] T021 [US2] Format table with ID, Status, Title, Description columns in src/lib/ui.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Status and Content (Priority: P2)

**Goal**: Enable users to update task content (title/description) or mark tasks as complete

**Independent Test**: Can be tested by creating tasks, then using the update and done commands to modify them, and verifying changes appear correctly.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US3] Integration test for update command in tests/integration/test_update_command.py
- [ ] T023 [P] [US3] Integration test for done command in tests/integration/test_done_command.py

### Implementation for User Story 3

- [X] T024 [P] [US3] Add update functionality to TaskService in src/services/task_service.py
- [X] T025 [P] [US3] Add done/mark-complete functionality to TaskService in src/services/task_service.py
- [X] T026 [US3] Implement update command in CLI application in src/cli/todo_app.py
- [X] T027 [US3] Implement done command in CLI application in src/cli/todo_app.py
- [X] T028 [US3] Add success panel display for update/done operations in src/lib/ui.py
- [X] T029 [US3] Add error panel for invalid ID operations in src/lib/ui.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Remove Tasks (Priority: P2)

**Goal**: Enable users to remove tasks from their list by ID

**Independent Test**: Can be tested by creating tasks, then using the delete command to remove them, and verifying they no longer appear in the list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T030 [P] [US4] Integration test for delete command in tests/integration/test_delete_command.py

### Implementation for User Story 4

- [X] T031 [US4] Add delete functionality to TaskService in src/services/task_service.py
- [X] T032 [US4] Implement delete command in CLI application in src/cli/todo_app.py
- [X] T033 [US4] Add success panel display for delete operation in src/lib/ui.py
- [X] T034 [US4] Add error panel for invalid ID operations in src/lib/ui.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Command Loop and Exit Functionality

**Goal**: Implement persistent command loop and exit functionality as specified

**Independent Test**: Can be tested by running the application and using various commands, then exiting.

### Implementation

- [X] T035 Implement persistent command loop in src/cli/todo_app.py
- [X] T036 Add exit command functionality in src/cli/todo_app.py
- [X] T037 Handle invalid command input with appropriate messaging in src/cli/todo_app.py
- [X] T038 Add error panel for non-existent task ID operations in src/lib/ui.py

**Checkpoint**: Complete application with all required commands and error handling

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T039 [P] Documentation updates in README.md
- [X] T040 Code cleanup and refactoring
- [ ] T041 [P] Additional unit tests in tests/unit/
- [X] T042 Run quickstart.md validation
- [X] T043 Complete integration testing across all commands

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Command Loop Phase**: Depends on all user stories being complete
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model validation in tests/unit/models/test_task.py"
Task: "Integration test for add command in tests/integration/test_add_command.py"

# Launch all models for User Story 1 together:
Task: "Implement Task model with validation rules in src/models/task.py"
Task: "Create TaskService with add functionality in src/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add Command Loop → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence