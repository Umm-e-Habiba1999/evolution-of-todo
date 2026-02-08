"""Main FastAPI application for Phase II Todo API."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import auth, todos
from .database import engine
from sqlmodel import SQLModel
from . import models  # Import all models to register them


# Initialize database
def init_db():
    from . import models  # Import all models to register them with SQLModel
    SQLModel.metadata.create_all(bind=engine)


# Create FastAPI app
app = FastAPI(
    title="Phase II - Todo API",
    description="Todo application with authentication",
    version="2.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this to specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(todos.router)


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/")
def read_root():
    return {"message": "Welcome to Phase II Todo API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}