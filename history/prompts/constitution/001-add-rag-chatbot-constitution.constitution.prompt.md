---
id: 001
title: Add RAG Chatbot Constitution
stage: constitution
date: 2025-12-20
surface: agent
model: Qwen Code
feature: RAG-Chatbot
branch: main
user: DELL
command: /sp.constitution
labels: [constitution, rag-chatbot, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
Project: Integrated RAG Chatbot Development for a Published Book

Objective:
Build and embed a Retrieval-Augmented Generation (RAG) chatbot within a published book platform that can accurately answer user questions based on the book's content, including responses restricted to user-selected text only.

Core principles:
- Grounded responses strictly based on retrieved book content
- Zero hallucination (no information outside the provided context)
- Clear, concise, and reader-friendly explanations
- Reproducible and auditable RAG pipeline
- Privacy-safe handling of user-selected text

Technology standards:
- LLM: Qwen (via Cohere API)
- Backend: FastAPI
- Vector database: Qdrant Cloud (Free Tier)
- Relational database: Neon Serverless PostgreSQL
- Embedding & retrieval orchestration: SpecifyPlus
- Frontend embedding: In-book chat widget or UI component

RAG behavior rules:
- The chatbot MUST answer only from retrieved documents
- If information is not found in retrieved context, respond with:
  "This information is not available in the provided content."
- When user selects specific text, the chatbot must:
  - Restrict retrieval strictly to that selection
  - Ignore all other book content
- No speculative, inferred, or external knowledge is allowed

Data handling standards:
- Book content must be chunked with semantic boundaries
- Each chunk must include:
  - Source ID
  - Page/section reference
  - Chunk metadata
- All embeddings stored in Qdrant
- Metadata and chat logs stored in Neon PostgreSQL

API & architecture constraints:
- FastAPI must expose:
  - Query endpoint
  - Selected-text query endpoint
  - Health/status endpoint
- Asynchronous request handling required
- Clear separation between:
  - Retrieval layer
  - Generation layer
  - Storage layer

Evaluation criteria:
- Response accuracy strictly matches source text
- Latency under acceptable limits for real-time chat
- Correct handling of edge cases (empty context, vague queries)
- Proper fallback responses when context is missing

Security & reliability:
- API keys stored securely via environment variables
- Rate limiting enabled
- Input sanitization for user queries
- Graceful error handling without exposing system internals

Success criteria:
- Chatbot answers are fully grounded in book content
- Selected-text-only queries work flawlessly
- No hallucinated responses observed
- System deploys successfully using specified tools
- Passes functional, accuracy, and context-restriction testing
```

## Response snapshot

I have successfully created the project constitution for your Integrated RAG Chatbot Development project. Here's the summary:

- **New Version**: 1.0.0 (initial version)
- **Bump Rationale**: This is the initial constitution for the Integrated RAG Chatbot Development project, incorporating all specified principles and requirements.
- **Files Updated**: `.specify/memory/constitution.md`
- **Suggested Commit Message**: `docs: add constitution for RAG Chatbot project v1.0.0`

The constitution now contains:
- Six clearly defined core principles based on your requirements
- Technology standards section outlining your specified stack
- Architecture and data handling constraints
- Governance section with compliance procedures
- Proper versioning with today's date (2025-12-20) as both ratification and amendment date

The constitution incorporates all your specified requirements including grounded responses, zero hallucination, privacy-safe handling, reproducible pipeline, clear explanations, context-restricted retrieval, security measures, and all technical constraints.

## Outcome

- ✅ Impact: Created initial project constitution with all specified requirements
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md
- 🔁 Next prompts: Build feature specifications based on this constitution
- 🧠 Reflection: Successfully mapped all requirements to appropriate constitution sections

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a