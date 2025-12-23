from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class Book(BaseModel):
    book_id: str
    title: str
    author: str
    isbn: Optional[str] = None
    publication_date: Optional[str] = None
    total_chunks: int = 0
    ingestion_status: str  # e.g., "completed", "in-progress", "failed"
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class BookCreate(BaseModel):
    title: str
    author: str
    isbn: Optional[str] = None
    publication_date: Optional[str] = None