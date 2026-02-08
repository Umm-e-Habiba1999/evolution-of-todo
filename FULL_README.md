# Todo App - Evolution of Todo

This is a full-stack Todo application with a FastAPI backend and Next.js frontend. The application includes user authentication, task management, and a modern UI.

## Features

- User registration and authentication (JWT)
- Task creation, editing, and deletion
- Task status management (complete/incomplete)
- Responsive UI with Tailwind CSS
- Real-time updates

## Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

## Quick Setup

### Method 1: Using the PowerShell Script (Windows)

```bash
# Run the automated setup script
.\start_app.ps1
```

### Method 2: Manual Setup

#### Backend Setup

1. Navigate to the project directory:
```bash
cd evolution-of-todo
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install backend dependencies:
```bash
pip install -r requirements.txt
```

4. Start the backend server:
```bash
python run_server.py --reload
```

The backend will be available at `http://localhost:8000`

#### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install frontend dependencies:
```bash
npm install
```

3. Set up environment variables:
```bash
cp .env.local.example .env.local  # if available
```

4. Start the frontend development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## Environment Variables

### Backend (.env)

```env
# Database Configuration
DATABASE_URL=sqlite:///./todo_app.db

# JWT Secret Key (change this in production!)
JWT_SECRET_KEY=your-super-secret-jwt-key-change-this-in-production
```

### Frontend (frontend/.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

## API Documentation

Once the backend is running, you can access:

- Interactive API docs: `http://localhost:8000/docs`
- Alternative API docs: `http://localhost:8000/redoc`
- OpenAPI schema: `http://localhost:8000/openapi.json`

## Project Structure

```
evolution-of-todo/
├── src/
│   └── phase2/           # FastAPI backend
│       ├── main.py       # Main application
│       ├── models/       # Data models
│       ├── routes/       # API routes
│       ├── repository/   # Database operations
│       └── services/     # Business logic
├── frontend/             # Next.js frontend
│   ├── pages/            # Page components
│   ├── components/       # Reusable components
│   ├── public/           # Static assets
│   └── styles/           # Global styles
├── requirements.txt      # Python dependencies
└── package.json          # Node.js dependencies
```

## Scripts

- `start_app.ps1`: Automated setup and run script for Windows
- `start_app.bat`: Batch script for Windows
- `setup_and_run.py`: Python script for setup and run
- `run_server.py`: Backend server runner
- `start-frontend.js`: Frontend server runner

## Troubleshooting

### Common Issues

1. **Port already in use**: Make sure ports 8000 (backend) and 3000 (frontend) are free
2. **Dependency issues**: Make sure to install dependencies in both backend and frontend
3. **CORS errors**: The backend is configured to allow all origins during development

### Resetting the Application

To clear cached data and start fresh:

```bash
# Backend
rm todo_app.db  # Remove SQLite database

# Frontend
rm -rf frontend/.next  # Clear Next.js cache
```

## Development

For development, run both servers with hot reloading enabled:

- Backend: `python run_server.py --reload`
- Frontend: `npm run dev`

Changes to the backend will restart the server automatically.
Changes to the frontend will update the browser automatically.

## Production Build

### Backend

The backend is ready for production with proper error handling and logging.

### Frontend

Build for production:

```bash
cd frontend
npm run build
npm start
```

## API Endpoints

### Authentication

- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get JWT tokens
- `POST /api/auth/refresh` - Refresh access token

### Tasks (require authentication)

- `GET /api/{user_id}/tasks` - Get all user tasks
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{task_id}` - Get a specific task
- `PUT /api/{user_id}/tasks/{task_id}` - Replace a task
- `PATCH /api/{user_id}/tasks/{task_id}` - Update a task partially
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Mark task as complete
- `PATCH /api/{user_id}/tasks/{task_id}/incomplete` - Mark task as incomplete

All task endpoints require a valid JWT token in the Authorization header: `Bearer <token>`.