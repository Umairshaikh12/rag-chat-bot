# Quickstart validation script

# 1. Check if all required environment variables are set
import os

required_env_vars = [
    "NEON_DATABASE_URL",
    "QDRANT_API_KEY", 
    "QDRANT_ENDPOINT",
    "COHERE_API_KEY",
    "SECRET_KEY"
]

missing_vars = []
for var in required_env_vars:
    if not os.getenv(var):
        missing_vars.append(var)

if missing_vars:
    print(f"Missing required environment variables: {missing_vars}")
    print("Please set these variables before running the application.")
    exit(1)

print("✓ All required environment variables are set")

# 2. Check if dependencies are installed
try:
    import fastapi
    import uvicorn
    import qdrant_client
    import cohere
    import pydantic
    import asyncpg
    print("✓ All required dependencies are installed")
except ImportError as e:
    print(f"✗ Missing dependency: {e}")
    exit(1)

# 3. Test basic imports from our application
try:
    from src.config.settings import settings
    from src.config.database import get_qdrant_client
    from src.services.cohere_client import CohereClient
    print("✓ Application modules can be imported successfully")
except ImportError as e:
    print(f"✗ Error importing application modules: {e}")
    exit(1)

print("\nQuickstart validation passed! The application is ready to run.")
print("To start the application, run: uvicorn src.api.main:app --reload")