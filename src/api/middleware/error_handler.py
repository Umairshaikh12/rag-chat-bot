from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def error_handler(request: Request, call_next):
    try:
        response = await call_next(request)
        return response
    except HTTPException as e:
        logger.error(f"HTTP error: {e.status_code} - {e.detail}")
        return JSONResponse(
            status_code=e.status_code,
            content={"error": "HTTP Exception", "message": e.detail}
        )
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"error": "Internal Server Error", "message": "An unexpected error occurred"}
        )