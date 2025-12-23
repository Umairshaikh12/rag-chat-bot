import pytest
from src.services.embedding_service import EmbeddingService


def test_embedding_service_creation():
    """Test that EmbeddingService can be initialized"""
    service = EmbeddingService()
    assert service is not None


def test_create_single_embedding():
    """Test creating a single embedding"""
    service = EmbeddingService()
    text = "This is a test sentence."
    embedding = service.create_embedding(text)
    
    # Check that embedding is a list of floats
    assert isinstance(embedding, list)
    assert len(embedding) > 0
    assert all(isinstance(val, float) for val in embedding)


def test_create_multiple_embeddings():
    """Test creating multiple embeddings"""
    service = EmbeddingService()
    texts = ["First sentence.", "Second sentence."]
    embeddings = service.create_embeddings(texts)
    
    # Check that we got embeddings for each text
    assert len(embeddings) == len(texts)
    assert all(isinstance(embedding, list) for embedding in embeddings)
    assert all(len(embedding) > 0 for embedding in embeddings)