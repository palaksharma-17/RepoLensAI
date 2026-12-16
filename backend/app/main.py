
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.repositories import router as repository_router


# Locate the frontend folder
BASE_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = BASE_DIR / "frontend"


# Initialize FastAPI
app = FastAPI(
    title="GitHub Repository Code Explainer",
    description="AI-powered GitHub repository analysis and code explanation",
    version="0.1.0"
)


# Register repository API routes
app.include_router(repository_router)


# Serve the frontend files
app.mount(
    "/",
    StaticFiles(directory=str(FRONTEND_DIR), html=True),
    name="frontend"
)

