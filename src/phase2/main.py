"""FastAPI application for Phase II - Todo REST API with Authentication."""

from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, HTMLResponse

from .routes.auth import router as auth_router
from .routes.todos import router as todos_router
from .routes.ai import router as ai_router
from .repository.todo_repository import TaskRepository
from .repository.user_repository import UserRepository
from .services.auth_service import AuthService
from .db import init_db, get_session
from .utils.errors import (
    TodoError,
    TodoNotFoundError,
    ValidationError,
    AuthenticationError,
)


# ============================================================================
# Application State (Shared Singletons)
# ============================================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler for startup and shutdown events."""
    # Initialize database tables on startup
    init_db()
    yield


# Initialize FastAPI application
app = FastAPI(
    title="Phase II - Todo REST API",
    description="REST API for managing todos with JWT authentication and multi-user support.",
    version="2.0.0",
    lifespan=lifespan,
)


# Configure CORS with specific origins for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:3002",
        "http://localhost:3003",
        "http://localhost:3004",
        "http://localhost:3005",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
        "http://127.0.0.1:3002",
        "http://127.0.0.1:3003",
        "http://127.0.0.1:3004",
        "http://127.0.0.1:3005",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "*"  # Allow all origins during development
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include all API routers (they use shared repositories via dependencies)
app.include_router(auth_router)
app.include_router(todos_router)


# ============================================================================
# Exception Handlers
# ============================================================================


@app.exception_handler(TodoNotFoundError)
async def todo_not_found_handler(request: Request, exc: TodoNotFoundError):
    """Handle TodoNotFoundError with HTTP 404 status."""
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)},
    )


@app.exception_handler(ValidationError)
async def validation_error_handler(request: Request, exc: ValidationError):
    """Handle ValidationError with HTTP 422 status."""
    return JSONResponse(
        status_code=422,
        content={"detail": str(exc)},
    )


@app.exception_handler(AuthenticationError)
async def authentication_error_handler(request: Request, exc: AuthenticationError):
    """Handle AuthenticationError with HTTP 401 status."""
    return JSONResponse(
        status_code=401,
        content={"detail": str(exc)},
    )


@app.exception_handler(TodoError)
async def generic_todo_error_handler(request: Request, exc: TodoError):
    """Handle all TodoError subclasses with HTTP 500 status."""
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal server error: {str(exc)}"},
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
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
        h2 { color: #374151; margin-top: 30px; margin-bottom: 15px; }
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
        .auth { background: #dc2626; color: white; }
        .url { color: #667eea; font-family: monospace; }
        .description { color: #6b7280; margin: 10px 0; line-height: 1.6; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th { background: #f3f4f6; padding: 12px; text-align: left; border-bottom: 2px solid #667eea; }
        td { padding: 10px 12px; border-bottom: 1px solid #e5e7eb; }
        code { background: #fef3c7; padding: 2px 6px; border-radius: 3px; font-family: monospace; }
        .badge {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 11px;
            font-weight: 600;
            margin-left: 5px;
        }
        .badge-auth { background: #fee2e2; color: #dc2626; }
        .badge-public { background: #d1fae5; color: #059669; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Phase II - Todo REST API (v2.0)</h1>
        <p style="color: #6b7280; margin-bottom: 30px;">
            A REST API for todo management with JWT authentication and multi-user support.
        </p>

        <h2>Authentication Endpoints</h2>
        <div class="endpoint">
            <h3>1. Register User <span class="method post">POST</span> <span class="badge badge-public">Public</span></h3>
            <div class="url">/api/auth/register</div>
            <div class="description">
                Creates a new user account.<br>
                <strong>Request:</strong> username, email, password<br>
                <strong>Response:</strong> 201 Created with user info
            </div>
        </div>

        <div class="endpoint">
            <h3>2. Login <span class="method post">POST</span> <span class="badge badge-public">Public</span></h3>
            <div class="url">/api/auth/login</div>
            <div class="description">
                Authenticates user and returns JWT tokens.<br>
                <strong>Request:</strong> username_or_email, password<br>
                <strong>Response:</strong> 200 OK with access_token, refresh_token
            </div>
        </div>

        <div class="endpoint">
            <h3>3. Refresh Token <span class="method post">POST</span> <span class="badge badge-public">Public</span></h3>
            <div class="url">/api/auth/refresh</div>
            <div class="description">
                Refreshes access token using refresh token.<br>
                <strong>Request:</strong> refresh_token<br>
                <strong>Response:</strong> 200 OK with new access_token
            </div>
        </div>

        <h2>Task Endpoints (Require Bearer Token)</h2>

        <div class="endpoint">
            <h3>4. Create Task <span class="method post">POST</span> <span class="badge badge-auth">Auth</span></h3>
            <div class="url">/api/tasks</div>
            <div class="description">
                Creates a new task for the authenticated user.<br>
                <strong>Headers:</strong> Authorization: Bearer &lt;token&gt;<br>
                <strong>Request:</strong> title, description<br>
                <strong>Response:</strong> 201 Created with task
            </div>
        </div>

        <div class="endpoint">
            <h3>5. List Tasks <span class="method get">GET</span> <span class="badge badge-auth">Auth</span></h3>
            <div class="url">/api/tasks</div>
            <div class="description">
                Retrieves all tasks for the authenticated user.<br>
                <strong>Headers:</strong> Authorization: Bearer &lt;token&gt;<br>
                <strong>Response:</strong> 200 OK with array of tasks
            </div>
        </div>

        <div class="endpoint">
            <h3>6. Get Task <span class="method get">GET</span> <span class="badge badge-auth">Auth</span></h3>
            <div class="url">/api/tasks/{task_id}</div>
            <div class="description">
                Retrieves a specific task by ID.<br>
                <strong>Headers:</strong> Authorization: Bearer &lt;token&gt;<br>
                <strong>Response:</strong> 200 OK or 404 Not Found
            </div>
        </div>

        <div class="endpoint">
            <h3>7. Replace Task <span class="method put">PUT</span> <span class="badge badge-auth">Auth</span></h3>
            <div class="url">/api/tasks/{task_id}</div>
            <div class="description">
                Replaces entire task with new data.<br>
                <strong>Headers:</strong> Authorization: Bearer &lt;token&gt;<br>
                <strong>Request:</strong> title, description, status<br>
                <strong>Response:</strong> 200 OK with updated task
            </div>
        </div>

        <div class="endpoint">
            <h3>8. Update Task <span class="method patch">PATCH</span> <span class="badge badge-auth">Auth</span></h3>
            <div class="url">/api/tasks/{task_id}</div>
            <div class="description">
                Updates specific fields of a task.<br>
                <strong>Headers:</strong> Authorization: Bearer &lt;token&gt;<br>
                <strong>Request:</strong> (optional: title, description, status)<br>
                <strong>Response:</strong> 200 OK with updated task
            </div>
        </div>

        <div class="endpoint">
            <h3>9. Delete Task <span class="method delete">DELETE</span> <span class="badge badge-auth">Auth</span></h3>
            <div class="url">/api/tasks/{task_id}</div>
            <div class="description">
                Deletes a task permanently.<br>
                <strong>Headers:</strong> Authorization: Bearer &lt;token&gt;<br>
                <strong>Response:</strong> 204 No Content
            </div>
        </div>

        <div class="endpoint">
            <h3>10. Mark Complete <span class="method patch">PATCH</span> <span class="badge badge-auth">Auth</span></h3>
            <div class="url">/api/tasks/{task_id}/complete</div>
            <div class="description">
                Marks a task as complete.<br>
                <strong>Headers:</strong> Authorization: Bearer &lt;token&gt;<br>
                <strong>Response:</strong> 200 OK with updated task
            </div>
        </div>

        <div class="endpoint">
            <h3>11. Mark Incomplete <span class="method patch">PATCH</span> <span class="badge badge-auth">Auth</span></h3>
            <div class="url">/api/tasks/{task_id}/incomplete</div>
            <div class="description">
                Marks a task as incomplete.<br>
                <strong>Headers:</strong> Authorization: Bearer &lt;token&gt;<br>
                <strong>Response:</strong> 200 OK with updated task
            </div>
        </div>

        <div style="margin-top: 30px; padding: 20px; background: #fef3c7; border-radius: 8px;">
            <h3 style="margin: 0 0 15px 0; color: #92400e;">Data Model</h3>
            <table>
                <tr><th>Field</th><th>Type</th><th>Constraints</th><th>Default</th></tr>
                <tr><td><code>id</code></td><td>integer</td><td>auto-increment</td><td>auto-assigned</td></tr>
                <tr><td><code>user_id</code></td><td>integer</td><td>references User.id</td><td>required</td></tr>
                <tr><td><code>title</code></td><td>string</td><td>1-100 chars</td><td>required</td></tr>
                <tr><td><code>description</code></td><td>string</td><td>1-280 chars</td><td>required</td></tr>
                <tr><td><code>status</code></td><td>enum</td><td>"complete" or "incomplete"</td><td>"incomplete"</td></tr>
            </table>
        </div>

        <div style="margin-top: 30px; padding: 20px; background: #fee2e2; border-radius: 8px;">
            <h3 style="margin: 0 0 15px 0; color: #dc2626;">Security</h3>
            <p><strong>JWT Authentication:</strong> All task endpoints require Bearer token in Authorization header.</p>
            <p><strong>User Isolation:</strong> Users can only access their own tasks. Accessing other users' tasks returns 404.</p>
            <p><strong>Token Expiry:</strong> Access token: 15 minutes, Refresh token: 7 days</p>
        </div>

        <div style="margin-top: 30px; padding: 15px; background: #dbeafe; border-radius: 8px; text-align: center;">
            <h3 style="margin: 0 0 10px 0; color: #1e40af;">Links</h3>
            <p>
                <strong>Interactive Swagger UI:</strong> <a href="/docs" style="color: #1e40af;">/docs</a><br><br>
                <strong>OpenAPI JSON:</strong> <a href="/openapi.json" style="color: #1e40af;">/openapi.json</a>
            </p>
        </div>

        <div style="margin-top: 30px; text-align: center; color: #9ca3af; font-size: 12px;">
            <p>Phase II - FastAPI REST API with JWT Auth | Built with Spec-Driven Development</p>
        </div>
    </div>
</body>
</html>
"""


@app.get("/redoc")
async def redoc_html():
    """Custom ReDoc page without CDN dependency."""
    return HTMLResponse(content=REDOC_HTML)
