import asyncio
from typing import List, Dict, Any
from src.config.database import get_qdrant_client
from src.services.embedding_service import EmbeddingService
from src.models.book import Book, BookCreate
from src.models.book_chunk import BookChunk, BookChunkCreate
from qdrant_client.http import models as rest
import logging
import re

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataIngestionService:
    def __init__(self):
        self.qdrant_client = get_qdrant_client()
        self.embedding_service = EmbeddingService()
    
    def chunk_text(self, text: str, chunk_size: int = 512) -> List[Dict[str, Any]]:
        """
        Split text into semantic chunks of approximately chunk_size tokens
        """
        # This is a simple approach - in a real implementation, we'd use more sophisticated
        # text segmentation that respects sentence and paragraph boundaries
        sentences = re.split(r'(?<=[.!?]) +', text)
        
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            # If adding the next sentence would exceed the chunk size, save the current chunk
            if len(current_chunk) + len(sentence) > chunk_size and current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = sentence
            else:
                current_chunk += " " + sentence if current_chunk else sentence
        
        # Add the last chunk if it has content
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return [{"content": chunk, "metadata": {"type": "text"}} for chunk in chunks]
    
    def store_chunks_in_qdrant(self, book_id: str, chunks: List[Dict[str, Any]]) -> List[str]:
        """
        Store the chunks in Qdrant with embeddings
        """
        chunk_ids = []
        points = []
        
        for i, chunk_data in enumerate(chunks):
            content = chunk_data["content"]
            metadata = chunk_data.get("metadata", {})
            
            # Create embedding for the content
            embedding = self.embedding_service.create_embedding(content)
            
            # Create a unique chunk ID
            chunk_id = f"{book_id}_chunk_{i:04d}"
            chunk_ids.append(chunk_id)
            
            # Prepare the point for Qdrant
            point = rest.PointStruct(
                id=chunk_id,
                vector=embedding,
                payload={
                    "book_id": book_id,
                    "content": content,
                    "section_reference": metadata.get("section_reference", f"Section {i+1}"),
                    "page_reference": metadata.get("page_reference", str(i+1)),
                    "metadata": metadata
                }
            )
            points.append(point)
        
        # Upload all points to Qdrant
        self.qdrant_client.upsert(
            collection_name="book_chunks",
            points=points
        )
        
        logger.info(f"Stored {len(chunks)} chunks for book {book_id} in Qdrant")
        return chunk_ids
    
    def ingest_book_content(self, book_id: str, title: str, author: str, content: str) -> Dict[str, Any]:
        """
        Main method to ingest book content: chunk, embed, and store
        """
        try:
            # Chunk the book content
            chunks = self.chunk_text(content)
            
            # Store chunks in Qdrant
            chunk_ids = self.store_chunks_in_qdrant(book_id, chunks)
            
            # Return ingestion summary
            return {
                "book_id": book_id,
                "title": title,
                "author": author,
                "total_chunks": len(chunks),
                "chunk_ids": chunk_ids,
                "status": "completed"
            }
        except Exception as e:
            logger.error(f"Error ingesting book content: {str(e)}")
            return {
                "book_id": book_id,
                "title": title,
                "author": author,
                "total_chunks": 0,
                "chunk_ids": [],
                "status": "failed",
                "error": str(e)
            }