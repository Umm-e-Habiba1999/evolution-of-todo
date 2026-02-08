"""Database configuration for Phase II using SQLModel and Neon/PostgreSQL."""

import os
from typing import Generator
from dotenv import load_dotenv
from sqlmodel import SQLModel, create_engine, Session

# Load environment variables from .env file
load_dotenv()

# Neon connection string (PostgreSQL)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo.db")

# Fix for Neon/Render which often requires sslmode
if DATABASE_URL and "postgresql" in DATABASE_URL and "sslmode" not in DATABASE_URL:
    if "?" in DATABASE_URL:
        DATABASE_URL += "&sslmode=require"
    else:
        DATABASE_URL += "?sslmode=require"

engine = create_engine(DATABASE_URL, echo=False)


def init_db():
    """Create database tables."""
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """Dependency for getting database sessions."""
    with Session(engine) as session:
        yield session