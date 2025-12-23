from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class UserQuery(BaseModel):
    query_id: str
    session_id: str
    original_query: str
    processed_query: Optional[str] = None
    selected_text: Optional[str] = None  # For selected-text-only queries
    retrieval_results: Optional[Dict[str, Any]] = None  # Results from vector search
    processing_status: str  # "pending", "completed", "failed"
    timestamp: Optional[datetime] = None
    response: Optional[str] = None
    context_attribution: Optional[Dict[str, Any]] = None  # Which chunks contributed to the response


class UserQueryCreate(BaseModel):
    session_id: str
    original_query: str
    selected_text: Optional[str] = None
    processing_status: str = "pending"