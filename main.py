"""
Separate FastAPI project — Movies API (feature-based, functional style).
Reference: movies_validators.py (unchanged).
Run: uvicorn main:app --reload
"""

import os

from dotenv import load_dotenv  # type: ignore
from fastapi import FastAPI  # type: ignore

from movies.routes import router

load_dotenv()

app = FastAPI(title=os.getenv("APP_NAME", "Movies API"), debug=os.getenv("DEBUG", "false").lower() == "true")
app.include_router(router)
