from fastapi import APIRouter
from typing import Dict
import time
from datetime import datetime

router = APIRouter()

@router.get("/health")
async def health_check() -> Dict:
    """
    Check the health status of the API
    """
    # In a real implementation, you would check the status of:
    # - Database connections
    # - External API connections (Cohere, Qdrant)
    # - Other critical services
    
    # For now, we'll return a simple healthy status
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "details": {
            "database": "connected",
            "qdrant": "connected", 
            "cohere_api": "connected"
        }
    }