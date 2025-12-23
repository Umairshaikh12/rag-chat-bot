from typing import List, Dict, Any
from src.services.cohere_client import CohereClient
from src.models.user_query import UserQuery
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class GenerationService:
    def __init__(self):
        self.cohere_client = CohereClient()
    
    def generate_response(self, query: str, context_chunks: List[Dict[str, Any]]) -> str:
        """
        Generate a response based on the query and provided context chunks
        """
        try:
            # Format the context from the retrieved chunks
            context_texts = []
            for chunk in context_chunks:
                chunk_text = f"Section: {chunk.get('section_reference', 'N/A')}, Page: {chunk.get('page_reference', 'N/A')}\n"
                chunk_text += f"Content: {chunk.get('content', '')}\n"
                context_texts.append(chunk_text)
            
            # Generate response using the Cohere client
            response = self.cohere_client.generate_response(query, context_texts)
            
            return response
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return "I'm sorry, but I couldn't generate a response at this time. Please try again later."
    
    def generate_fallback_response(self, query: str) -> str:
        """
        Generate a fallback response when context is insufficient
        """
        return f"I couldn't find relevant information to answer your question: '{query}'. This information might not be available in the provided content."