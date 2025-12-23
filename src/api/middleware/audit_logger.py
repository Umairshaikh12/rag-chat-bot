import logging
from datetime import datetime
from typing import Dict, Any
import json

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AuditLogger:
    def __init__(self):
        # In a real implementation, this would connect to a more robust logging system
        # or send logs to an external service
        pass
    
    def log_user_action(self, user_id: str, action: str, details: Dict[str, Any] = None):
        """
        Log a user action for audit purposes
        """
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "action": action,
            "details": details or {}
        }
        
        logger.info(f"AUDIT: {json.dumps(log_entry)}")
    
    def log_security_event(self, event_type: str, details: Dict[str, Any] = None):
        """
        Log a security-related event
        """
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": event_type,
            "details": details or {}
        }
        
        logger.warning(f"SECURITY: {json.dumps(log_entry)}")
    
    def log_api_request(self, user_id: str, endpoint: str, method: str, response_code: int):
        """
        Log API requests for monitoring and auditing
        """
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "endpoint": endpoint,
            "method": method,
            "response_code": response_code
        }
        
        logger.info(f"API_REQUEST: {json.dumps(log_entry)}")

# Create a global instance
audit_logger = AuditLogger()