from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class BookChunk(BaseModel):
    chunk_id: str
    book_id: str
    section_reference: str
    page_reference: str
    content: str
    embedding: Optional[List[float]] = None
    metadata: Optional[dict] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class BookChunkCreate(BaseModel):
    book_id: str
    section_reference: str
    page_reference: str
    content: str
    metadata: Optional[dict] = None