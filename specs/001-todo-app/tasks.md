---
description: "Task list template for feature implementation"
---

# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/001-todo-app/`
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

- [x] T001 Create project structure per implementation plan
- [x] T002 [P] Create src/models directory
- [x] T003 [P] Create src/services directory
- [x] T004 [P] Create src/cli directory
- [x] T005 [P] Create tests/unit directory

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 [P] Create Task model in src/models/task.py
- [x] T007 [P] Create in-memory task storage mechanism in src/services/task_service.py
- [x] T008 Create console menu interface in src/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create and view tasks in a simple console application

**Independent Test**: Can be fully tested by adding a task and viewing the task list, delivering the basic value of a todo application

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Unit test for Task model in tests/unit/test_task.py
- [ ] T010 [P] [US1] Unit test for task addition functionality in tests/unit/test_task_service.py

### Implementation for User Story 1

- [x] T011 [P] [US1] Implement Task class with id, title, description, completed fields in src/models/task.py
- [x] T012 [US1] Implement in-memory storage with auto-incrementing IDs in src/services/task_service.py
- [x] T013 [US1] Implement add_task function in src/services/task_service.py
- [x] T014 [US1] Implement get_all_tasks function in src/services/task_service.py
- [x] T015 [US1] Add "Add Task" menu option to console interface in src/cli/main.py
- [x] T016 [US1] Add "View Tasks" menu option to console interface in src/cli/main.py
- [x] T017 [US1] Implement console input for task title and description in src/cli/main.py
- [x] T018 [US1] Implement task display formatting in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

**Goal**: Allow users to modify or remove existing tasks by selecting a task by its ID

**Independent Test**: Can be fully tested by updating and deleting tasks independently, delivering the ability to maintain the task list

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US2] Unit test for task update functionality in tests/unit/test_task_service.py
- [ ] T020 [P] [US2] Unit test for task delete functionality in tests/unit/test_task_service.py

### Implementation for User Story 2

- [x] T021 [US2] Implement update_task function in src/services/task_service.py
- [x] T022 [US2] Implement delete_task function in src/services/task_service.py
- [x] T023 [US2] Add "Update Task" menu option to console interface in src/cli/main.py
- [x] T024 [US2] Add "Delete Task" menu option to console interface in src/cli/main.py
- [x] T025 [US2] Implement console input for task ID and updates in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P3)

**Goal**: Allow users to track the completion status of their tasks by toggling completion status

**Independent Test**: Can be fully tested by marking tasks as complete/incomplete, delivering the ability to track task progress

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US3] Unit test for toggle completion functionality in tests/unit/test_task_service.py

### Implementation for User Story 3

- [x] T027 [US3] Implement toggle_task_completion function in src/services/task_service.py
- [x] T028 [US3] Add "Mark Task Complete/Incomplete" menu option to console interface in src/cli/main.py
- [x] T029 [US3] Implement console input for task ID and completion toggle in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T030 [P] Add validation for task title (not empty) in src/models/task.py
- [x] T031 [P] Add error handling for invalid menu choices in src/cli/main.py
- [x] T032 Add error handling for invalid task IDs in src/cli/main.py
- [x] T033 [P] Add graceful exit functionality in src/cli/main.py
- [x] T034 [P] Add user-friendly error messages in src/cli/main.py
- [x] T035 Add validation and error handling in src/services/task_service.py
- [x] T036 Run quickstart.md validation

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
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