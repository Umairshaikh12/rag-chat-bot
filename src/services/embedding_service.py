from typing import List
from src.services.cohere_client import CohereClient


class EmbeddingService:
    def __init__(self):
        self.cohere_client = CohereClient()
    
    def create_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Create embeddings for the provided texts using the Cohere client
        """
        return self.cohere_client.embed_text(texts)
    
    def create_embedding(self, text: str) -> List[float]:
        """
        Create embedding for a single text
        """
        embeddings = self.cohere_client.embed_text([text])
        return embeddings[0] if embeddings else []