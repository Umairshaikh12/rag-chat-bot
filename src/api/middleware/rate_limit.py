from fastapi import Request, HTTPException
from collections import defaultdict
import time
from typing import Dict
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Simple in-memory rate limiter (in production, use Redis or similar)
request_counts: Dict[str, list] = defaultdict(list)

def rate_limit(max_requests: int = 10, window: int = 60):
    """
    Rate limiting middleware
    max_requests: Maximum number of requests allowed
    window: Time window in seconds
    """
    async def rate_limit_middleware(request: Request, call_next):
        # Get client IP
        client_ip = request.client.host
        
        # Get current time
        current_time = time.time()
        
        # Clean old requests outside the window
        request_counts[client_ip] = [
            req_time for req_time in request_counts[client_ip] 
            if current_time - req_time < window
        ]
        
        # Check if rate limit is exceeded
        if len(request_counts[client_ip]) >= max_requests:
            logger.warning(f"Rate limit exceeded for IP: {client_ip}")
            raise HTTPException(
                status_code=429,
                detail="Rate limit exceeded. Please try again later."
            )
        
        # Add current request
        request_counts[client_ip].append(current_time)
        
        # Continue with the request
        response = await call_next(request)
        return response
    
    return rate_limit_middleware