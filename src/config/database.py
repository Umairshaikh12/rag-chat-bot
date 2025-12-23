import asyncpg
from qdrant_client import QdrantClient
from qdrant_client.http import models as rest
from typing import Optional
from src.config.settings import settings
import logging

# Initialize Qdrant client
qdrant_client: Optional[QdrantClient] = None

def init_qdrant_client():
    global qdrant_client
    if settings.qdrant_api_key:
        qdrant_client = QdrantClient(
            url=settings.qdrant_endpoint,
            api_key=settings.qdrant_api_key,
        )
    else:
        # For local development without API key
        qdrant_client = QdrantClient(
            url=settings.qdrant_endpoint,
        )
    
    # Create the collection for book chunks if it doesn't exist
    try:
        qdrant_client.get_collection("book_chunks")
    except:
        # Create collection with appropriate vector configuration
        qdrant_client.create_collection(
            collection_name="book_chunks",
            vectors_config=rest.VectorParams(size=1536, distance=rest.Distance.COSINE),  # Assuming 1536-dim embeddings
        )
        logging.info("Created 'book_chunks' collection in Qdrant")

def get_qdrant_client():
    if qdrant_client is None:
        init_qdrant_client()
    return qdrant_client

# PostgreSQL connection pool
async def get_db_pool():
    pool = await asyncpg.create_pool(
        dsn=settings.neon_database_url,
        min_size=5,
        max_size=20,
        command_timeout=60,
    )
    return pool