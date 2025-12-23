# Quickstart Guide: Integrated RAG Chatbot for Published Book

## Overview
This guide will help you quickly set up and run the RAG Chatbot for your published book. The system allows readers to ask questions about book content and receive answers grounded in the actual text.

## Prerequisites
- Python 3.11+
- pip package manager
- Git
- Access to Cohere API (for Qwen model access)
- Access to Qdrant Cloud (for vector storage)
- Access to Neon Serverless PostgreSQL (for metadata storage)

## Environment Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
Create a `.env` file in the project root with the following:
```env
NEON_DATABASE_URL=your_neon_database_url
QDRANT_API_KEY=your_qdrant_api_key
QDRANT_ENDPOINT=your_qdrant_endpoint
COHERE_API_KEY=your_cohere_api_key
SECRET_KEY=your_secret_key_for_jwt
DEBUG=false  # Set to true for development
```

## Book Content Ingestion

1. Prepare your book content:
- Ensure your book content is in a text format (plain text, PDF, or similar)
- Organize content by chapters/sections with clear references

2. Run the ingestion script:
```bash
python -m src.services.data_ingestion_service --book-path path/to/your/book.txt --book-title "Your Book Title" --book-author "Your Name"
```

This will:
- Split the book content into semantic chunks
- Generate embeddings for each chunk
- Store chunks in Qdrant vector database
- Store metadata in PostgreSQL

## Running the Application

1. Start the FastAPI server:
```bash
uvicorn src.api.main:app --reload --port 8000
```

2. The API will be available at `http://localhost:8000`

## Testing the API

### Full-book Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your_jwt_token" \
  -d '{
    "question": "What is the main theme of the book?"
  }'
```

### Selected-text Query
```bash
curl -X POST http://localhost:8000/selected-text-query \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your_jwt_token" \
  -d '{
    "question": "What does this paragraph mean?",
    "selectedText": "This is the paragraph the user selected..."
  }'
```

### Health Check
```bash
curl http://localhost:8000/health
```

## API Documentation
Once the server is running, you can access the interactive API documentation at:
- `http://localhost:8000/docs` (Swagger UI)
- `http://localhost:8000/redoc` (ReDoc)

## Docker Deployment (Optional)

1. Build the Docker image:
```bash
docker build -t rag-chatbot .
```

2. Run the container:
```bash
docker run -d -p 8000:8000 --env-file .env rag-chatbot
```

## Troubleshooting

1. **Qdrant Connection Issues**: Verify your QDRANT_ENDPOINT and QDRANT_API_KEY are correct
2. **Database Connection Issues**: Check your NEON_DATABASE_URL format and credentials
3. **API Key Issues**: Ensure COHERE_API_KEY is valid and has the right permissions
4. **Embedding Generation Issues**: Verify Cohere API access and check rate limits

## Next Steps

1. Integrate the chatbot UI into your book platform
2. Customize the response formatting for your book's style
3. Set up monitoring and logging for production use
4. Implement additional features based on user feedback