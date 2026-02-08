"""Vercel serverless function entry point for FastAPI app."""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.phase2.main import app

# Export the app for Vercel
handler = app

# For Vercel serverless, we need to expose the app
app_v1 = app
