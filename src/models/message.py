from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class Message(BaseModel):
    message_id: str
    session_id: str
    sender_type: str  # "user" or "system"
    content: str
    timestamp: Optional[datetime] = None
    context_chunks: Optional[List[str]] = []  # IDs of chunks used to generate the response
    query_mode: Optional[str] = None  # "full-book" or "selected-text-only"


class MessageCreate(BaseModel):
    session_id: str
    sender_type: str
    content: str
    context_chunks: Optional[List[str]] = []
    query_mode: Optional[str] = None