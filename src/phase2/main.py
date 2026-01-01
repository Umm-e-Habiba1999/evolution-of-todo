"""FastAPI application for Phase II - Todo REST API."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from phase2.api.todos import router as todos_router
from phase2.repository.todo_repository import TaskRepository
from phase2.utils.errors import (
    TodoError,
    TodoNotFoundError,
    ValidationError,
)


# ============================================================================
# Lifespan Event Handler
# ============================================================================


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler for startup and shutdown events."""
    # Startup
    if repository is None:
        raise RuntimeError("Failed to initialize repository")
    yield
    # Shutdown (if needed)


# Initialize FastAPI application
app = FastAPI(
    title="Phase II - Todo REST API",
    description="REST API for managing todos with in-memory storage. Provides CRUD operations for todo items with validation and proper HTTP status codes.",
    version="1.0.0",
    lifespan=lifespan,
)


# Configure CORS with permissive settings for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Initialize repository
repository = TaskRepository()


# Include all API routers
app.include_router(todos_router)


# ============================================================================
# Exception Handlers
# ============================================================================


@app.exception_handler(TodoNotFoundError)
async def todo_not_found_handler(request, exc: TodoNotFoundError):
    """Handle TodoNotFoundError with HTTP 404 status."""
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)},
    )


@app.exception_handler(ValidationError)
async def validation_error_handler(request, exc: ValidationError):
    """Handle ValidationError with HTTP 422 status."""
    return JSONResponse(
        status_code=422,
        content={"detail": str(exc)},
    )


@app.exception_handler(TodoError)
async def generic_todo_error_handler(request, exc: TodoError):
    """Handle all TodoError subclasses with HTTP 500 status."""
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal server error: {str(exc)}"},
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc: Exception):
    """Handle all other exceptions with HTTP 500 status."""
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )
