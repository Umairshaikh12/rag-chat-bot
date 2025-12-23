<!-- 
Sync Impact Report:
- Version change: N/A → 1.0.0
- Added sections: All principles and sections for the RAG Chatbot project
- Templates requiring updates: N/A (new constitution)
- Follow-up TODOs: None
-->

# Integrated RAG Chatbot Development Constitution

## Core Principles

### Grounded Responses
Responses must be strictly based on retrieved book content with zero hallucination. The system MUST answer only from retrieved documents. If information is not found in retrieved context, respond with: "This information is not available in the provided content."

### Privacy-Safe Handling
User-selected text must be handled in a privacy-safe manner. No speculative, inferred, or external knowledge is allowed beyond what is explicitly provided in the selected context.

### Reproducible and Auditable Pipeline
RAG pipeline must be reproducible and auditable. Each chunk must include: Source ID, Page/section reference, and Chunk metadata to ensure traceability from response back to source.

### Clear and Reader-Friendly Explanations
All responses must be clear, concise, and reader-friendly. The system should focus on providing explanations that enhance the reader's understanding of the book content.

### Context-Restricted Retrieval
When user selects specific text, restrict retrieval strictly to that selection. The system must ignore all other book content and provide answers only from the user-selected text.

### Secure and Reliable Operations
API keys stored securely via environment variables, rate limiting enabled, proper input sanitization for user queries, and graceful error handling without exposing system internals.

## Technology Standards

The following technology stack shall be used for implementation:

- LLM: Qwen (via Cohere API)
- Backend: FastAPI
- Vector database: Qdrant Cloud (Free Tier)
- Relational database: Neon Serverless PostgreSQL
- Embedding & retrieval orchestration: SpecifyPlus
- Frontend embedding: In-book chat widget or UI component

## Architecture and Data Handling Constraints

The system must implement the following architecture and data handling:

- Book content must be chunked with semantic boundaries
- All embeddings stored in Qdrant
- Metadata and chat logs stored in Neon PostgreSQL
- FastAPI must expose: Query endpoint, Selected-text query endpoint, Health/status endpoint
- Asynchronous request handling required
- Clear separation between: Retrieval layer, Generation layer, Storage layer
- Response accuracy must strictly match source text
- Latency under acceptable limits for real-time chat
- Correct handling of edge cases (empty context, vague queries)
- Proper fallback responses when context is missing

## Governance

This constitution governs all aspects of the RAG Chatbot development project. All implementations must adhere to these principles. Any deviation from these principles requires explicit amendment to this constitution with proper justification and review. Compliance checks must be performed during code reviews and testing phases.

**Version**: 1.0.0 | **Ratified**: 2025-12-20 | **Last Amended**: 2025-12-20