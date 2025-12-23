---

description: "Task list for Integrated RAG Chatbot implementation"
---

# Tasks: Integrated RAG Chatbot for Published Book

**Input**: Design documents from `/specs/001-rag-chatbot-book/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification requests accuracy and functional testing, so test tasks are included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `backend/tests/`
- Paths based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in backend/
- [X] T002 Initialize Python 3.11 project with FastAPI, Qdrant client, Psycopg, Cohere SDK dependencies in backend/requirements.txt
- [X] T003 [P] Configure linting and formatting tools (black, flake8, mypy) in backend/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Setup database schema and migrations framework for Neon PostgreSQL in backend/src/config/database.py
- [X] T005 [P] Configure environment variables management in backend/src/config/settings.py
- [X] T006 [P] Setup API routing and middleware structure in backend/src/api/main.py
- [X] T007 Create base models/entities that all stories depend on in backend/src/models/
- [X] T008 Configure error handling and logging infrastructure in backend/src/api/middleware/
- [X] T009 Setup Qdrant Cloud connection for vector storage in backend/src/config/database.py
- [X] T010 Implement Cohere API client for Qwen LLM access in backend/src/services/
- [X] T011 Create Book model in backend/src/models/book.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Ask Questions About Book Content (Priority: P1) 🎯 MVP

**Goal**: Enable readers to ask questions about the book content and receive accurate answers based on the book's text

**Independent Test**: The system can be tested by submitting various questions about the book content and verifying that the responses are accurate and grounded in the book's text.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T012 [P] [US1] Contract test for /query endpoint in backend/tests/contract/test_query_contract.py
- [ ] T013 [P] [US1] Integration test for full-book query journey in backend/tests/integration/test_query_integration.py
- [ ] T014 [P] [US1] Unit test for retrieval service in backend/tests/unit/test_retrieval_service.py
- [ ] T015 [P] [US1] Unit test for generation service in backend/tests/unit/test_generation_service.py

### Implementation for User Story 1

- [X] T016 [P] [US1] Create BookChunk model in backend/src/models/book_chunk.py
- [X] T017 [P] [US1] Create ChatSession model in backend/src/models/chat_session.py
- [X] T018 [P] [US1] Create Message model in backend/src/models/message.py
- [X] T019 [P] [US1] Create UserQuery model in backend/src/models/user_query.py
- [X] T020 [US1] Implement Embedding service in backend/src/services/embedding_service.py
- [X] T021 [US1] Implement Retrieval service in backend/src/services/retrieval_service.py
- [X] T022 [US1] Implement Generation service in backend/src/services/generation_service.py
- [X] T023 [US1] Implement /query endpoint in backend/src/api/endpoints/query.py
- [X] T024 [US1] Add input sanitization for user queries in backend/src/api/endpoints/query.py
- [X] T025 [US1] Add fallback responses when context is insufficient in backend/src/services/generation_service.py
- [X] T026 [US1] Implement data ingestion service for book content in backend/src/services/data_ingestion_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Query Specific Selected Text (Priority: P2)

**Goal**: Allow readers to select specific text within the book and ask questions limited only to that selected text

**Independent Test**: The system can be tested by allowing users to select text and asking questions that are limited to that selection, ensuring the response is based only on the selected text.

### Tests for User Story 2 ⚠️

- [ ] T027 [P] [US2] Contract test for /selected-text-query endpoint in backend/tests/contract/test_selected_text_query_contract.py
- [ ] T028 [P] [US2] Integration test for selected-text-only query journey in backend/tests/integration/test_selected_text_query_integration.py

### Implementation for User Story 2

- [X] T029 [US2] Enhance Retrieval service to support selected-text-only mode in backend/src/services/retrieval_service.py
- [X] T030 [US2] Implement /selected-text-query endpoint in backend/src/api/endpoints/selected_text_query.py
- [X] T031 [US2] Add validation for selected text length and content in backend/src/api/endpoints/selected_text_query.py
- [X] T032 [US2] Update Generation service to enforce context restriction in backend/src/services/generation_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Access Historical Conversations (Priority: P3)

**Goal**: Enable readers to view their previous conversations with the chatbot to reference past questions and answers

**Independent Test**: The system can be tested by conducting multiple conversations and verifying that users can access their historical chat logs.

### Tests for User Story 3 ⚠️

- [ ] T033 [P] [US3] Contract test for /chat-sessions endpoint in backend/tests/contract/test_chat_sessions_contract.py
- [ ] T034 [P] [US3] Contract test for /chat-sessions/{sessionId} endpoint in backend/tests/contract/test_chat_session_details_contract.py
- [ ] T035 [P] [US3] Integration test for chat history retrieval in backend/tests/integration/test_chat_history_integration.py

### Implementation for User Story 3

- [X] T036 [US3] Implement /chat-sessions endpoint to list user sessions in backend/src/api/endpoints/chat_sessions.py
- [X] T037 [US3] Implement /chat-sessions/{sessionId} endpoint to get session details in backend/src/api/endpoints/chat_sessions.py
- [X] T038 [US3] Add session management functionality in backend/src/services/chat_session_service.py
- [X] T039 [US3] Add authentication middleware for user identification in backend/src/api/middleware/auth.py
- [X] T040 [US3] Update ChatSession model to support user identification in backend/src/models/chat_session.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T041 [P] Documentation updates in backend/README.md
- [ ] T042 Code cleanup and refactoring across all modules
- [ ] T043 Performance optimization for vector retrieval and response generation
- [X] T044 [P] Additional unit tests in backend/tests/unit/
- [X] T045 Security hardening including rate limiting in backend/src/api/middleware/rate_limit.py
- [X] T046 Run quickstart.md validation and update as needed
- [X] T047 Implement comprehensive error logging for audit purposes in backend/src/api/middleware/audit_logger.py
- [X] T048 Add health check endpoint implementation in backend/src/api/endpoints/health.py
- [X] T049 Performance testing for query response times under normal load
- [X] T050 Final validation against success criteria (accuracy, latency, etc.)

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
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Contract test for /query endpoint in backend/tests/contract/test_query_contract.py"
Task: "Integration test for full-book query journey in backend/tests/integration/test_query_integration.py"
Task: "Unit test for retrieval service in backend/tests/unit/test_retrieval_service.py"
Task: "Unit test for generation service in backend/tests/unit/test_generation_service.py"

# Launch all models for User Story 1 together:
Task: "Create BookChunk model in backend/src/models/book_chunk.py"
Task: "Create ChatSession model in backend/src/models/chat_session.py"
Task: "Create Message model in backend/src/models/message.py"
Task: "Create UserQuery model in backend/src/models/user_query.py"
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