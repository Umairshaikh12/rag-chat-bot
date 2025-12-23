import time
import asyncio
from src.services.retrieval_service import RetrievalService
from src.services.generation_service import GenerationService


def performance_test():
    """
    Simple performance test to measure query response times
    """
    # Initialize services
    retrieval_service = RetrievalService()
    generation_service = GenerationService()
    
    # Sample query
    test_query = "What is the main theme of the book?"
    
    # Measure response time
    start_time = time.time()
    
    # Retrieve relevant chunks
    retrieved_chunks = retrieval_service.retrieve_relevant_chunks(
        query=test_query,
        top_k=5
    )
    
    # Generate response
    if retrieved_chunks:
        answer = generation_service.generate_response(test_query, retrieved_chunks)
    else:
        answer = generation_service.generate_fallback_response(test_query)
    
    end_time = time.time()
    
    response_time = end_time - start_time
    
    print(f"Query: {test_query}")
    print(f"Response time: {response_time:.2f} seconds")
    print(f"Number of chunks retrieved: {len(retrieved_chunks)}")
    print(f"Answer preview: {answer[:100]}...")
    
    # Check if response time is within acceptable limits (5 seconds as per requirements)
    if response_time <= 5.0:
        print("✓ Response time is within acceptable limits (< 5 seconds)")
        return True
    else:
        print("✗ Response time exceeds acceptable limits (> 5 seconds)")
        return False


if __name__ == "__main__":
    performance_test()