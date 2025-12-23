from fastapi import APIRouter, HTTPException
from typing import Optional
import html
import logging
from pydantic import BaseModel
from src.services.retrieval_service import RetrievalService
from src.services.generation_service import GenerationService
from src.services.embedding_service import EmbeddingService

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()

class SelectedTextQueryRequest(BaseModel):
    question: str
    selectedText: str
    sessionId: Optional[str] = None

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

def validate_selected_text(selected_text: str) -> bool:
    """
    Validate the selected text meets minimum requirements
    """
    if not selected_text or len(selected_text.strip()) < 10:
        return False
    return True

@router.post("/selected-text-query")
async def query_selected_text(request: SelectedTextQueryRequest):
    """
    Submit a question that will be answered only based on the provided selected text, ignoring all other book content
    """
    try:
        # Sanitize inputs
        sanitized_question = sanitize_input(request.question)
        sanitized_selected_text = sanitize_input(request.selectedText)
        
        # Validate selected text
        if not validate_selected_text(sanitized_selected_text):
            raise HTTPException(
                status_code=400, 
                detail="Selected text is too short or invalid. Please select more content."
            )
        
        # Initialize services
        retrieval_service = RetrievalService()
        generation_service = GenerationService()
        
        # Retrieve relevant chunks from the selected text only
        retrieved_chunks = retrieval_service.retrieve_relevant_chunks(
            query=sanitized_question,
            selected_text=sanitized_selected_text
        )
        
        if not retrieved_chunks:
            # Return fallback response if no relevant chunks found in selected text
            fallback_response = generation_service.generate_fallback_response(sanitized_question)
            return {
                "answer": fallback_response,
                "contextAttribution": [],
                "queryMode": "selected-text-only",
                "sessionId": request.sessionId
            }
        
        # Generate response based on retrieved context from selected text
        answer = generation_service.generate_response(sanitized_question, retrieved_chunks)
        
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
            "queryMode": "selected-text-only",
            "sessionId": request.sessionId
        }
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error processing selected text query: {str(e)}")
        raise HTTPException(status_code=500, detail="Error processing selected text query")