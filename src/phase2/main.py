"""FastAPI application for Phase II - Todo REST API."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, HTMLResponse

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


# ============================================================================
# Custom ReDoc Endpoint (Static HTML - No CDN)
# ============================================================================


REDOC_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Phase II - Todo REST API - ReDoc</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        h1 {
            color: #667eea;
            margin-bottom: 20px;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }
        .endpoint {
            background: #f9fafb;
            border-left: 4px solid #667eea;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
        }
        .endpoint h3 {
            color: #374151;
            margin: 0 0 10px 0;
        }
        .method {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 4px;
            font-weight: 600;
            margin-right: 10px;
            font-size: 12px;
        }
        .method.get { background: #10b981; color: white; }
        .method.post { background: #f59e0b; color: white; }
        .method.put { background: #3b82f6; color: white; }
        .method.patch { background: #8b5cf6; color: white; }
        .method.delete { background: #ef4444; color: white; }
        .url { color: #667eea; font-family: monospace; }
        .description { color: #6b7280; margin: 10px 0; line-height: 1.6; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th { background: #f3f4f6; padding: 12px; text-align: left; border-bottom: 2px solid #667eea; }
        td { padding: 10px 12px; border-bottom: 1px solid #e5e7eb; }
        code { background: #fef3c7; padding: 2px 6px; border-radius: 3px; font-family: monospace; }
    </style>
</head>
<body>
    <div class="container">
        <h1>📘 Phase II - Todo REST API</h1>
        <p style="color: #6b7280; margin-bottom: 30px;">
            A clean, spec-driven REST API for todo management built with FastAPI.
        </p>

        <div class="endpoint">
            <h3>1. Create Todo <span class="method post">POST</span></h3>
            <div class="url">/api/todos</div>
            <div class="description">
                Creates a new todo item with title and description.<br>
                <strong>Response:</strong> 201 Created with Todo object
            </div>
            <table>
                <tr><th>Field</th><th>Type</th><th>Required</th><th>Description</th></tr>
                <tr><td><code>title</code></td><td>string</td><td>Yes</td><td>1-100 characters</td></tr>
                <tr><td><code>description</code></td><td>string</td><td>Yes</td><td>1-280 characters</td></tr>
            </table>
        </div>

        <div class="endpoint">
            <h3>2. List All Todos <span class="method get">GET</span></h3>
            <div class="url">/api/todos</div>
            <div class="description">
                Retrieves all todos in the system.<br>
                <strong>Response:</strong> 200 OK with array of Todos
            </div>
        </div>

        <div class="endpoint">
            <h3>3. Get Single Todo <span class="method get">GET</span></h3>
            <div class="url">/api/todos/{id}</div>
            <div class="description">
                Retrieves a specific todo by ID.<br>
                <strong>Response:</strong> 200 OK or 404 Not Found
            </div>
        </div>

        <div class="endpoint">
            <h3>4. Update Todo (Full) <span class="method put">PUT</span></h3>
            <div class="url">/api/todos/{id}</div>
            <div class="description">
                Replaces entire todo with new data.<br>
                <strong>Response:</strong> 200 OK with updated Todo
            </div>
            <table>
                <tr><th>Field</th><th>Type</th><th>Required</th><th>Description</th></tr>
                <tr><td><code>title</code></td><td>string</td><td>Yes</td><td>1-100 characters</td></tr>
                <tr><td><code>description</code></td><td>string</td><td>Yes</td><td>1-280 characters</td></tr>
                <tr><td><code>status</code></td><td>enum</td><td>Yes</td><td>"complete" or "incomplete"</td></tr>
            </table>
        </div>

        <div class="endpoint">
            <h3>5. Partial Update <span class="method patch">PATCH</span></h3>
            <div class="url">/api/todos/{id}</div>
            <div class="description">
                Updates specific fields of a todo.<br>
                <strong>Response:</strong> 200 OK with updated Todo
            </div>
            <p><em>All fields are optional - only provided fields are updated.</em></p>
        </div>

        <div class="endpoint">
            <h3>6. Delete Todo <span class="method delete">DELETE</span></h3>
            <div class="url">/api/todos/{id}</div>
            <div class="description">
                Removes a todo permanently.<br>
                <strong>Response:</strong> 204 No Content
            </div>
        </div>

        <div style="margin-top: 30px; padding: 20px; background: #fef3c7; border-radius: 8px;">
            <h3 style="margin: 0 0 15px 0; color: #92400e;">📊 Data Model</h3>
            <table>
                <tr><th>Field</th><th>Type</th><th>Constraints</th><th>Default</th></tr>
                <tr><td><code>id</code></td><td>integer</td><td>auto-increment</td><td>auto-assigned</td></tr>
                <tr><td><code>title</code></td><td>string</td><td>1-100 chars</td><td>required</td></tr>
                <tr><td><code>description</code></td><td>string</td><td>1-280 chars</td><td>required</td></tr>
                <tr><td><code>status</code></td><td>enum</td><td>"complete" or "incomplete"</td><td>"incomplete"</td></tr>
            </table>
        </div>

        <div style="margin-top: 30px; padding: 15px; background: #dbeafe; border-radius: 8px; text-align: center;">
            <h3 style="margin: 0 0 10px 0; color: #1e40af;">🔗 Links</h3>
            <p>
                <strong>Interactive Swagger UI:</strong> <a href="/docs" style="color: #1e40af;">/docs</a><br><br>
                <strong>OpenAPI JSON:</strong> <a href="/openapi.json" style="color: #1e40af;">/openapi.json</a><br><br>
                <strong>Frontend Test UI:</strong> <a href="http://localhost:3000" style="color: #1e40af;" target="_blank">http://localhost:3000</a>
            </p>
        </div>

        <div style="margin-top: 30px; text-align: center; color: #9ca3af; font-size: 12px;">
            <p>Phase II - FastAPI REST API | Built with ❤️ using Spec-Driven Development</p>
        </div>
    </div>
</body>
</html>
"""


@app.get("/redoc")
async def redoc_html():
    """Custom ReDoc page without CDN dependency."""
    return HTMLResponse(content=REDOC_HTML)
