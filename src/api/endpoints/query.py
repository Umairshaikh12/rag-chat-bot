from fastapi import APIRouter, HTTPException, Depends
from typing import Optional
import html
import logging
from src.models.user_query import UserQuery, UserQueryCreate
from src.services.retrieval_service import RetrievalService
from src.services.generation_service import GenerationService
from src.services.embedding_service import EmbeddingService
from src.config.settings import settings

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()

def sanitize_input(text: str) -> str:
    """
    Sanitize user input to prevent injection attacks
    """
    if not text:
        return text
    
    # Remove potentially harmful characters/sequences
    sanitized = html.escape(text)
    
    # Additional sanitization can be added here based on requirements
    return sanitized


@router.post("/query")
async def query_book(query_request: UserQueryCreate):
    """
    Submit a question about the book content to be answered based on the book content using full-book contextual search
    """
    try:
        # Sanitize the input
        sanitized_query = sanitize_input(query_request.original_query)
        
        # Initialize services
        retrieval_service = RetrievalService()
        generation_service = GenerationService()
        
        # Retrieve relevant chunks
        retrieved_chunks = retrieval_service.retrieve_relevant_chunks(
            query=sanitized_query,
            book_id=query_request.session_id  # Using session_id as book_id placeholder for now
        )
        
        if not retrieved_chunks:
            # Return fallback response if no relevant chunks found
            fallback_response = generation_service.generate_fallback_response(sanitized_query)
            return {
                "answer": fallback_response,
                "contextAttribution": [],
                "queryMode": "full-book",
                "sessionId": query_request.session_id
            }
        
        # Generate response based on retrieved context
        answer = generation_service.generate_response(sanitized_query, retrieved_chunks)
        
        # Format context attribution
        context_attribution = [
            {
                "chunkId": chunk["chunk_id"],
                "sectionReference": chunk["section_reference"],
                "pageReference": chunk["page_reference"],
                "contentPreview": chunk["content"][:100] + "..." if len(chunk["content"]) > 100 else chunk["content"]
            }
            for chunk in retrieved_chunks
        ]
        
        return {
            "answer": answer,
            "contextAttribution": context_attribution,
            "queryMode": "full-book",
            "sessionId": query_request.session_id
        }
        
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        raise HTTPException(status_code=500, detail="Error processing query")