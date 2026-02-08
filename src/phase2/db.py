"""Database configuration and session management."""

import os
from sqlmodel import create_engine, Session
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URL from environment variables, default to SQLite for hackathon
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Force SQLite if it contains postgresql to prevent confusion during hackathon
if "postgresql" in DATABASE_URL.lower():
    print("WARNING: PostgreSQL detected in DATABASE_URL. Using SQLite for hackathon instead.")
    DATABASE_URL = "sqlite:///./todo_app.db"

# Create engine
engine = create_engine(DATABASE_URL, echo=False)  # Changed to False to reduce verbosity


def get_session():
    """Get a database session."""
    with Session(engine) as session:
        yield session


def init_db():
    """Initialize the database by creating all tables."""
    from .models.user import User
    from .models.todo import Todo
    from sqlmodel import SQLModel

    # Create all tables
    SQLModel.metadata.create_all(engine)