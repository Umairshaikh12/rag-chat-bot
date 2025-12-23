import cohere
from typing import List, Dict, Any
from src.config.settings import settings


class CohereClient:
    def __init__(self):
        self.client = cohere.Client(settings.cohere_api_key)
        self.model = "command-r-plus"  # Using Command R+ which supports the Qwen model via Cohere
    
    def generate_response(self, prompt: str, context: List[str] = None) -> str:
        """
        Generate a response using the Cohere client with the Qwen model
        """
        # Prepare the context if provided
        context_str = ""
        if context:
            context_str = "Context:\n" + "\n".join(context) + "\n\n"
        
        # Construct the full prompt
        full_prompt = f"{context_str}Question: {prompt}\n\nAnswer: "
        
        # Generate response using Cohere
        response = self.client.generate(
            model=self.model,
            prompt=full_prompt,
            max_tokens=500,  # Adjust based on requirements
            temperature=0.3,  # Lower temperature for more consistent, factual responses
        )
        
        return response.generations[0].text.strip()
    
    def embed_text(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for the provided texts
        """
        response = self.client.embed(
            texts=texts,
            model="embed-multilingual-v3.0"  # Using Cohere's embedding model
        )
        
        return response.embeddings