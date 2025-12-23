# Implementation Plan: Integrated RAG Chatbot for Published Book

**Branch**: `001-rag-chatbot-book` | **Date**: 2025-12-21 | **Spec**: [link to spec.md]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a Retrieval-Augmented Generation (RAG) chatbot embedded within a book interface that answers user questions strictly from book content, including queries limited to user-selected text only. The system will use FastAPI for the backend, Qdrant Cloud for vector storage, Neon PostgreSQL for metadata and logs, and the Qwen LLM via Cohere API for response generation.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: FastAPI, Qdrant client, Psycopg, Cohere SDK, SpecifyPlus
**Storage**: Qdrant Cloud (vector database), Neon Serverless PostgreSQL (metadata/logs)
**Testing**: pytest
**Target Platform**: Linux server (cloud deployment)
**Project Type**: Web backend API with embedded UI component
**Performance Goals**: Respond to queries within 5 seconds under normal load conditions, support 99.5% uptime during peak usage
**Constraints**: <200ms p95 retrieval latency, <500ms response generation, context-restricted responses (no hallucinations)
**Scale/Scope**: Support multiple concurrent users, handle book content of various sizes (up to 1000+ pages), maintain 90%+ accuracy in context-restricted responses

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Grounded Responses: System will enforce responses based only on retrieved book content with zero hallucination
- ✅ Privacy-Safe Handling: User-selected text will be handled securely without external knowledge
- ✅ Reproducible and Auditable Pipeline: Each chunk will include Source ID, Page/section reference, and metadata for traceability
- ✅ Clear and Reader-Friendly Explanations: Responses will be optimized for reader comprehension
- ✅ Context-Restricted Retrieval: Selected-text-only mode will strictly limit responses to user-selected content
- ✅ Secure and Reliable Operations: API keys via env vars, input sanitization, rate limiting, error handling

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
backend/
├── src/
│   ├── models/
│   │   ├── book_chunk.py
│   │   ├── chat_session.py
│   │   ├── message.py
│   │   └── user_query.py
│   ├── services/
│   │   ├── embedding_service.py
│   │   ├── retrieval_service.py
│   │   ├── generation_service.py
│   │   └── data_ingestion_service.py
│   ├── api/
│   │   ├── main.py
│   │   ├── endpoints/
│   │   │   ├── query.py
│   │   │   ├── selected_text_query.py
│   │   │   └── health.py
│   │   └── middleware/
│   │       ├── auth.py
│   │       └── rate_limit.py
│   └── config/
│       ├── settings.py
│       └── database.py
├── tests/
│   ├── unit/
│   │   ├── models/
│   │   ├── services/
│   │   └── api/
│   ├── integration/
│   │   ├── retrieval/
│   │   └── generation/
│   └── contract/
│       └── api_contracts/
├── contracts/
│   └── openapi.json
├── data/
│   └── book_content/
├── requirements.txt
└── README.md
```

**Structure Decision**: Web application backend structure selected with clear separation of concerns between models, services, API endpoints, and configuration. This structure supports the required architecture with distinct layers for retrieval, generation, and storage as specified in the constitution.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
|           |            |                                     |