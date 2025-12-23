from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ChatSession(BaseModel):
    session_id: str
    user_id: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_active: bool = True
    metadata: Optional[dict] = None


class ChatSessionCreate(BaseModel):
    user_id: Optional[str] = None
    metadata: Optional[dict] = None