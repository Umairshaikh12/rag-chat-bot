from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.middleware.error_handler import error_handler
from src.config.settings import settings
from src.api.endpoints import query, selected_text_query, health, chat_sessions

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    debug=settings.debug,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add error handling middleware
app.middleware("http")(error_handler)

# Include API routes
app.include_router(query.router, prefix="/api/v1", tags=["query"])
app.include_router(selected_text_query.router, prefix="/api/v1", tags=["selected-text-query"])
app.include_router(chat_sessions.router, prefix="/api/v1", tags=["chat-sessions"])
app.include_router(health.router, prefix="/api/v1", tags=["health"])

@app.get("/")
async def root():
    return {"message": "RAG Chatbot API is running!"}