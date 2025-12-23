from typing import List, Dict, Any, Optional
from src.config.database import get_qdrant_client
from src.services.embedding_service import EmbeddingService
from qdrant_client.http import models as rest
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RetrievalService:
    def __init__(self):
        self.qdrant_client = get_qdrant_client()
        self.embedding_service = EmbeddingService()
    
    def retrieve_relevant_chunks(
        self,
        query: str,
        book_id: Optional[str] = None,
        top_k: int = 5,
        selected_text: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant chunks based on the query
        If selected_text is provided, only search within that text
        If book_id is provided, limit search to that book
        """
        try:
            # If selected_text is provided, we're in selected-text-only mode
            if selected_text:
                return self._retrieve_from_selected_text(query, selected_text, top_k)
            else:
                return self._retrieve_from_full_book(query, book_id, top_k)

        except Exception as e:
            logger.error(f"Error during retrieval: {str(e)}")
            return []

    def _retrieve_from_full_book(
        self,
        query: str,
        book_id: Optional[str] = None,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant chunks from the full book
        """
        # Create embedding for the query
        query_embedding = self.embedding_service.create_embedding(query)

        # Prepare filters
        filters = rest.Filter()

        # Add book filter if provided
        if book_id:
            filters.must.append(
                rest.FieldCondition(
                    key="book_id",
                    match=rest.MatchValue(value=book_id)
                )
            )

        # Perform the search
        search_results = self.qdrant_client.search(
            collection_name="book_chunks",
            query_vector=query_embedding,
            query_filter=filters,
            limit=top_k,
            with_payload=True,
            with_vectors=False
        )

        # Format the results
        retrieved_chunks = []
        for result in search_results:
            chunk_data = {
                "chunk_id": result.id,
                "content": result.payload.get("content", ""),
                "section_reference": result.payload.get("section_reference", ""),
                "page_reference": result.payload.get("page_reference", ""),
                "book_id": result.payload.get("book_id", ""),
                "score": result.score
            }
            retrieved_chunks.append(chunk_data)

        return retrieved_chunks

    def _retrieve_from_selected_text(
        self,
        query: str,
        selected_text: str,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant chunks specifically from the selected text
        This is a simplified implementation - in a real system, you might need to:
        1. Break the selected text into smaller chunks if it's very long
        2. Search for the most relevant parts within the selected text
        3. Return only results that are within the selected text bounds
        """
        # For now, we'll create an embedding of the selected text and find semantically similar chunks
        selected_text_embedding = self.embedding_service.create_embedding(selected_text)

        # We'll use the query embedding to find relevant parts
        query_embedding = self.embedding_service.create_embedding(query)

        # Perform a point search to find chunks that are similar to the selected text
        # In a real implementation, we'd have a more sophisticated approach
        search_results = self.qdrant_client.search(
            collection_name="book_chunks",
            query_vector=query_embedding,
            limit=top_k,
            with_payload=True,
            with_vectors=False,
            # We'd need to add a filter to only search within the selected text's context
            # For now, we'll just return the selected text as a single chunk if it's relevant
        )

        # For selected-text-only mode, we only return chunks that are within the selected text
        # In a real implementation, this would involve more complex logic to identify
        # which stored chunks overlap with the user's selected text
        retrieved_chunks = []
        for result in search_results:
            # Check if this chunk is within the selected text (simplified check)
            result_content = result.payload.get("content", "")
            if self._is_content_within_selected_text(result_content, selected_text):
                chunk_data = {
                    "chunk_id": result.id,
                    "content": result_content,
                    "section_reference": result.payload.get("section_reference", ""),
                    "page_reference": result.payload.get("page_reference", ""),
                    "book_id": result.payload.get("book_id", ""),
                    "score": result.score
                }
                retrieved_chunks.append(chunk_data)

        return retrieved_chunks

    def _is_content_within_selected_text(self, chunk_content: str, selected_text: str) -> bool:
        """
        Check if the chunk content is within or highly related to the selected text
        This is a simplified implementation - in reality, this would be more complex
        """
        # Convert both to lowercase for comparison
        chunk_lower = chunk_content.lower()
        selected_lower = selected_text.lower()

        # Check if the chunk content appears in the selected text
        return chunk_lower in selected_lower or selected_lower in chunk_lower
    
    def retrieve_chunks_by_ids(self, chunk_ids: List[str]) -> List[Dict[str, Any]]:
        """
        Retrieve specific chunks by their IDs
        """
        try:
            points = self.qdrant_client.retrieve(
                collection_name="book_chunks",
                ids=chunk_ids,
                with_payload=True,
                with_vectors=False
            )
            
            chunks = []
            for point in points:
                chunk_data = {
                    "chunk_id": point.id,
                    "content": point.payload.get("content", ""),
                    "section_reference": point.payload.get("section_reference", ""),
                    "page_reference": point.payload.get("page_reference", ""),
                    "book_id": point.payload.get("book_id", "")
                }
                chunks.append(chunk_data)
            
            return chunks
        except Exception as e:
            logger.error(f"Error retrieving chunks by IDs: {str(e)}")
            return []