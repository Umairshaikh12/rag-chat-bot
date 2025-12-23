from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
import logging
from pydantic import BaseModel
from src.models.chat_session import ChatSession, ChatSessionCreate

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()

# In-memory storage for chat sessions (in production, this would be a database)
chat_sessions: List[ChatSession] = []

class ChatSessionResponse(BaseModel):
    sessionId: str
    createdAt: Optional[str] = None
    updatedAt: Optional[str] = None
    isActive: bool = True

class ChatSessionDetailsResponse(BaseModel):
    session: ChatSessionResponse
    messages: List[dict]  # Simplified - in real implementation, would have proper message models

@router.get("/chat-sessions")
async def list_chat_sessions(
    user_id: Optional[str] = Query(None, description="Filter sessions by user ID")
):
    """
    Retrieve a list of the user's chat sessions
    """
    try:
        # Filter sessions by user_id if provided
        filtered_sessions = chat_sessions
        if user_id:
            filtered_sessions = [session for session in chat_sessions if session.user_id == user_id]
        
        # Format the response
        session_list = [
            ChatSessionResponse(
                sessionId=session.session_id,
                createdAt=session.created_at.isoformat() if session.created_at else None,
                updatedAt=session.updated_at.isoformat() if session.updated_at else None,
                isActive=session.is_active
            )
            for session in filtered_sessions
        ]
        
        return {"sessions": session_list}
        
    except Exception as e:
        logger.error(f"Error listing chat sessions: {str(e)}")
        raise HTTPException(status_code=500, detail="Error retrieving chat sessions")


@router.get("/chat-sessions/{session_id}")
async def get_chat_session(session_id: str):
    """
    Retrieve details of a specific chat session including messages
    """
    try:
        # Find the session
        session = next((s for s in chat_sessions if s.session_id == session_id), None)
        if not session:
            raise HTTPException(status_code=404, detail="Chat session not found")
        
        # In a real implementation, we would fetch the actual messages for this session
        # For now, we'll return an empty messages list
        session_response = ChatSessionResponse(
            sessionId=session.session_id,
            createdAt=session.created_at.isoformat() if session.created_at else None,
            updatedAt=session.updated_at.isoformat() if session.updated_at else None,
            isActive=session.is_active
        )
        
        details_response = ChatSessionDetailsResponse(
            session=session_response,
            messages=[]  # In real implementation, would fetch actual messages
        )
        
        return details_response
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error retrieving chat session {session_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Error retrieving chat session details")