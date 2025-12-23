from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from src.config.settings import settings
from typing import Optional
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

security = HTTPBearer()

def verify_token(token: str) -> Optional[dict]:
    """
    Verify the JWT token and return the payload if valid
    """
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        return payload
    except jwt.ExpiredSignatureError:
        logger.warning("Token has expired")
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        logger.warning("Invalid token")
        raise HTTPException(status_code=401, detail="Invalid token")

async def get_current_user(request: Request) -> Optional[str]:
    """
    Get the current user ID from the token
    """
    # In a real implementation, we would extract the token from headers
    # and verify it to get the user ID
    credentials: HTTPAuthorizationCredentials = await security(request)
    if not credentials:
        return None
    
    payload = verify_token(credentials.credentials)
    user_id = payload.get("user_id")
    
    return user_id