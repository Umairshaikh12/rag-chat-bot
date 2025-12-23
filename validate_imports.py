import sys
import os
sys.path.insert(0, os.path.abspath('.'))

# Try importing all the modules we created
try:
    from src.config.settings import settings
    print("✓ Settings module imported successfully")
except Exception as e:
    print(f"✗ Error importing settings: {e}")

try:
    from src.config.database import get_qdrant_client
    print("✓ Database module imported successfully")
except Exception as e:
    print(f"✗ Error importing database: {e}")

try:
    from src.services.cohere_client import CohereClient
    print("✓ Cohere client module imported successfully")
except Exception as e:
    print(f"✗ Error importing cohere client: {e}")

try:
    from src.services.embedding_service import EmbeddingService
    print("✓ Embedding service module imported successfully")
except Exception as e:
    print(f"✗ Error importing embedding service: {e}")

try:
    from src.services.retrieval_service import RetrievalService
    print("✓ Retrieval service module imported successfully")
except Exception as e:
    print(f"✗ Error importing retrieval service: {e}")

try:
    from src.services.generation_service import GenerationService
    print("✓ Generation service module imported successfully")
except Exception as e:
    print(f"✗ Error importing generation service: {e}")

try:
    from src.services.data_ingestion_service import DataIngestionService
    print("✓ Data ingestion service module imported successfully")
except Exception as e:
    print(f"✗ Error importing data ingestion service: {e}")

try:
    from src.services.chat_session_service import ChatSessionService
    print("✓ Chat session service module imported successfully")
except Exception as e:
    print(f"✗ Error importing chat session service: {e}")

try:
    from src.models.book import Book
    print("✓ Book model imported successfully")
except Exception as e:
    print(f"✗ Error importing book model: {e}")

try:
    from src.models.book_chunk import BookChunk
    print("✓ Book chunk model imported successfully")
except Exception as e:
    print(f"✗ Error importing book chunk model: {e}")

try:
    from src.models.chat_session import ChatSession
    print("✓ Chat session model imported successfully")
except Exception as e:
    print(f"✗ Error importing chat session model: {e}")

try:
    from src.models.message import Message
    print("✓ Message model imported successfully")
except Exception as e:
    print(f"✗ Error importing message model: {e}")

try:
    from src.models.user_query import UserQuery
    print("✓ User query model imported successfully")
except Exception as e:
    print(f"✗ Error importing user query model: {e}")

try:
    from src.api.endpoints.query import router as query_router
    print("✓ Query endpoint imported successfully")
except Exception as e:
    print(f"✗ Error importing query endpoint: {e}")

try:
    from src.api.endpoints.selected_text_query import router as selected_text_query_router
    print("✓ Selected text query endpoint imported successfully")
except Exception as e:
    print(f"✗ Error importing selected text query endpoint: {e}")

try:
    from src.api.endpoints.chat_sessions import router as chat_sessions_router
    print("✓ Chat sessions endpoint imported successfully")
except Exception as e:
    print(f"✗ Error importing chat sessions endpoint: {e}")

try:
    from src.api.endpoints.health import router as health_router
    print("✓ Health endpoint imported successfully")
except Exception as e:
    print(f"✗ Error importing health endpoint: {e}")

try:
    from src.api.middleware.auth import get_current_user
    print("✓ Auth middleware imported successfully")
except Exception as e:
    print(f"✗ Error importing auth middleware: {e}")

try:
    from src.api.middleware.rate_limit import rate_limit
    print("✓ Rate limit middleware imported successfully")
except Exception as e:
    print(f"✗ Error importing rate limit middleware: {e}")

try:
    from src.api.middleware.audit_logger import audit_logger
    print("✓ Audit logger imported successfully")
except Exception as e:
    print(f"✗ Error importing audit logger: {e}")

print("\nModule import validation completed!")