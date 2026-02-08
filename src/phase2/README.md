# Todo Application Backend

This is the backend for the Phase II Todo Full-Stack Application, built with FastAPI and following the Spec-Kit Plus conventions.

## 🚀 Features

- REST API endpoints for all 5 basic todo operations (create, read, update, delete, toggle complete/incomplete)
- JWT authentication for login, registration, and token verification
- User isolation (users can only access their own tasks)
- SQLModel ORM with Neon PostgreSQL
- Proper error handling and HTTP status codes
- Middleware to verify JWT token on every request

## 📁 Folder Structure

```
backend/
├── main.py                 # FastAPI app entry point
├── models.py               # SQLModel models
├── routes/                 # API route handlers
│   ├── auth.py            # Authentication routes
│   ├── todos.py           # Todo management routes
│   └── ai.py              # AI enhancement routes
├── repository/             # Database access layer
├── services/               # Business logic
├── utils/                  # Utility functions
├── agents/                 # AI agents
├── db.py                   # Database connection
├── auth.py                 # JWT / authentication helper
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
└── test_backend.py         # Backend structure test
```

## 🛠️ Tech Stack

- **FastAPI** - Modern, fast web framework
- **SQLModel** - SQL database library
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server
- **PostgreSQL** - Relational database
- **JWT** - JSON Web Token authentication
- **bcrypt** - Password hashing

## 🚀 Getting Started

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your database URL and JWT secret
   ```

3. **Run the server**
   ```bash
   uvicorn main:app --reload --port 8000
   ```

4. **API Documentation**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## 🔐 Authentication Flow

1. **Register** a new user with `/api/auth/register`
2. **Login** with `/api/auth/login` to get JWT tokens
3. **Include** the access token in the Authorization header for protected endpoints: `Authorization: Bearer <token>`
4. **Access** user-specific data with endpoints like `/api/tasks` (user_id is taken from JWT token)

## 📋 API Endpoints

### Authentication Endpoints
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get JWT tokens
- `POST /api/auth/refresh` - Refresh access token
- `POST /api/auth/logout` - Logout
- `GET /api/auth/verify` - Verify JWT token

### Todo Endpoints
- `GET /api/tasks` - Get all tasks for authenticated user
- `POST /api/tasks` - Create a new task for authenticated user
- `GET /api/tasks/{task_id}` - Get a specific task
- `PUT /api/tasks/{task_id}` - Replace a task
- `PATCH /api/tasks/{task_id}` - Update a task
- `DELETE /api/tasks/{task_id}` - Delete a task
- `PATCH /api/tasks/{task_id}/complete` - Mark task as complete
- `PATCH /api/tasks/{task_id}/incomplete` - Mark task as incomplete

## 🧪 Testing

Run the backend structure test:
```bash
python test_backend.py
```

## 🏆 Compliance

This backend follows the Spec-Kit Plus conventions and implements all Phase II requirements:
- ✅ Complete REST API with all 5 basic todo operations
- ✅ JWT authentication with user isolation
- ✅ SQLModel ORM with PostgreSQL
- ✅ Proper error handling and status codes
- ✅ Spec-Kit Plus folder structure