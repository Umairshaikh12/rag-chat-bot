# RAG Chatbot for Published Book

This is a Retrieval-Augmented Generation (RAG) chatbot embedded within a book interface that answers user questions strictly from book content, including queries limited to user-selected text only.

## Architecture

- **Backend Framework**: FastAPI
- **LLM Provider**: Qwen (via Cohere API)
- **Vector Store**: Qdrant Cloud (Free Tier)
- **Relational Database**: Neon Serverless PostgreSQL
- **RAG Orchestration**: SpecifyPlus

## Features

1. Ask Questions About Book Content (P1 - MVP)
2. Query Specific Selected Text (P2)
3. Access Historical Conversations (P3)

## API Endpoints

- `POST /api/v1/query` - Submit a question about the book content
- `POST /api/v1/selected-text-query` - Submit a question limited to selected text
- `GET /api/v1/chat-sessions` - List user's chat sessions
- `GET /api/v1/chat-sessions/{sessionId}` - Get chat session details
- `GET /api/v1/health` - Health check endpoint

## Setup

1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment:
   - On Windows: `venv\Scripts\activate`
   - On Unix/Mac: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Set up environment variables (see `.env.example`)
6. Run the application: `uvicorn src.api.main:app --reload`

## Environment Variables

Create a `.env` file with the following variables:

```
NEON_DATABASE_URL=your_neon_database_url
QDRANT_API_KEY=your_qdrant_api_key
QDRANT_ENDPOINT=your_qdrant_endpoint
COHERE_API_KEY=your_cohere_api_key
SECRET_KEY=your_secret_key_for_jwt
DEBUG=false  # Set to true for development
```

## Data Ingestion

To ingest book content into the system:

1. Prepare your book content in text format
2. Use the DataIngestionService to chunk, embed, and store the content in Qdrant

## Testing

Run the tests using pytest:

```bash
pytest tests/
```

## Security

- Rate limiting implemented to prevent abuse
- Input sanitization to prevent injection attacks
- JWT-based authentication for user sessions
- Comprehensive audit logging for security events

## Performance

- Vector retrieval optimized using Qdrant
- Async processing for concurrent requests
- Caching mechanisms for frequently accessed content

## Deployment

For production deployment:

1. Set DEBUG=false in environment variables
2. Use proper domain for CORS configuration
3. Implement proper logging and monitoring
4. Set up SSL certificates