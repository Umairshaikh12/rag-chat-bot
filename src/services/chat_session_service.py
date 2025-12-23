from typing import List, Optional
from datetime import datetime
from src.models.chat_session import ChatSession, ChatSessionCreate
import uuid

class ChatSessionService:
    def __init__(self):
        # In-memory storage for chat sessions (in production, this would be a database)
        self.sessions: List[ChatSession] = []
    
    def create_session(self, session_create: ChatSessionCreate) -> ChatSession:
        """
        Create a new chat session
        """
        session_id = str(uuid.uuid4())
        new_session = ChatSession(
            session_id=session_id,
            user_id=session_create.user_id,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            is_active=True,
            metadata=session_create.metadata
        )
        self.sessions.append(new_session)
        return new_session
    
    def get_session(self, session_id: str) -> Optional[ChatSession]:
        """
        Get a specific chat session by ID
        """
        for session in self.sessions:
            if session.session_id == session_id:
                return session
        return None
    
    def get_sessions_by_user(self, user_id: str) -> List[ChatSession]:
        """
        Get all sessions for a specific user
        """
        return [session for session in self.sessions if session.user_id == user_id]
    
    def update_session(self, session_id: str, is_active: bool = None) -> Optional[ChatSession]:
        """
        Update a chat session
        """
        for i, session in enumerate(self.sessions):
            if session.session_id == session_id:
                if is_active is not None:
                    self.sessions[i].is_active = is_active
                    self.sessions[i].updated_at = datetime.utcnow()
                return self.sessions[i]
        return None
    
    def deactivate_session(self, session_id: str) -> bool:
        """
        Deactivate a chat session
        """
        session = self.update_session(session_id, is_active=False)
        return session is not None