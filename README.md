# Evolution of Todo - Phase II: Full-Stack Web Application

A complete, multi-user todo application with authentication, built using Next.js, FastAPI, and PostgreSQL following spec-driven development principles.

## 🚀 Features

- ✅ Multi-user support with JWT authentication
- ✅ Full CRUD operations for todo tasks (Create, Read, Update, Delete)
- ✅ Toggle task completion status
- ✅ User isolation (users can only access their own tasks)
- ✅ Responsive web interface with Tailwind CSS
- ✅ Secure API with token-based authentication
- ✅ SQLModel ORM with Neon PostgreSQL database
- ✅ Spec-Kit Plus compliant monorepo structure

## 🛠️ Tech Stack

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe JavaScript
- **Tailwind CSS** - Utility-first CSS framework
- **React** - UI library

### Backend
- **Python 3.13+** - Programming language
- **FastAPI** - Modern, fast web framework
- **SQLModel** - SQL database library
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Database
- **PostgreSQL** - Relational database
- **Neon** - Serverless PostgreSQL

### Authentication
- **JWT** - JSON Web Token authentication
- **bcrypt** - Password hashing
- **python-jose** - JWT implementation

## 📋 API Endpoints

### Authentication Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register a new user |
| POST | `/api/auth/login` | Login and get JWT tokens |
| POST | `/api/auth/refresh` | Refresh access token |
| POST | `/api/auth/logout` | Logout (client-side) |
| GET | `/api/auth/verify` | Verify JWT token |

### Todo Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/{user_id}/tasks` | Get all tasks for user |
| POST | `/api/{user_id}/tasks` | Create a new task |
| GET | `/api/{user_id}/tasks/{task_id}` | Get a specific task |
| PUT | `/api/{user_id}/tasks/{task_id}` | Replace a task |
| PATCH | `/api/{user_id}/tasks/{task_id}` | Update a task |
| DELETE | `/api/{user_id}/tasks/{task_id}` | Delete a task |
| PATCH | `/api/{user_id}/tasks/{task_id}/complete` | Mark task as complete |
| PATCH | `/api/{user_id}/tasks/{task_id}/incomplete` | Mark task as incomplete |

## 🚀 Getting Started

### Prerequisites

- Node.js 18+ (for frontend)
- Python 3.13+ (for backend)
- PostgreSQL (or Neon account)

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd evolution-of-todo
   ```

2. **Navigate to backend directory**
   ```bash
   cd src/phase2
   ```

3. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # Or if using pyproject.toml:
   pip install .
   ```

5. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your database URL and JWT secret
   ```

6. **Run the backend server**
   ```bash
   cd src
   uvicorn phase2.main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   # or
   yarn install
   ```

3. **Set up environment variables**
   ```bash
   cp .env.local .env.local
   # Edit .env.local with your backend URL
   ```

4. **Run the development server**
   ```bash
   npm run dev
   # or
   yarn dev
   ```

5. **Open your browser**
   - Frontend: http://localhost:3000
   - Backend API docs: http://localhost:8000/docs

## 🔐 Authentication Flow

1. **User Registration**: New users register with username, email, and password
2. **Password Hashing**: Passwords are securely hashed using bcrypt
3. **JWT Token Generation**: Successful login generates access and refresh tokens
4. **Token Storage**: Frontend stores tokens in localStorage
5. **API Requests**: All authenticated requests include `Authorization: Bearer <token>` header
6. **Token Verification**: Backend verifies JWT tokens on each request
7. **User Isolation**: User ID from token is validated against URL parameters
8. **Token Refresh**: Access tokens expire after 15 minutes; refresh tokens allow renewal

## 🗄️ Database Schema

### User Table
- `id`: Primary key, auto-incrementing integer
- `username`: Unique string (3-50 chars)
- `email`: Unique string (valid email format)
- `password_hash`: Bcrypt hash of password
- `created_at`: Timestamp of account creation

### Todo Table
- `id`: Primary key, auto-incrementing integer
- `user_id`: Foreign key referencing User.id
- `title`: String (1-100 chars)
- `description`: String (1-280 chars)
- `status`: Enum ("complete", "incomplete"), default "incomplete"
- `created_at`: Timestamp of creation
- `updated_at`: Timestamp of last update

## 🏗️ Project Structure (Spec-Kit Plus)

```
evolution-of-todo/
├── .spec-kit/                  # Spec-Kit configuration
├── specs/                      # Specification documents
│   ├── overview.md            # Project overview
│   ├── architecture.md        # System architecture
│   ├── features/              # Feature specifications
│   │   ├── task-crud.md       # Task CRUD operations
│   │   └── authentication.md  # Authentication system
│   ├── api/                   # API specifications
│   │   └── rest-endpoints.md  # REST endpoint definitions
│   ├── database/              # Database schema
│   │   └── schema.md          # Database schema specification
│   └── ui/                    # UI/UX specifications
│       ├── components.md      # Component specifications
│       └── pages.md           # Page specifications
├── frontend/                  # Next.js frontend application
│   ├── src/
│   │   ├── app/              # Next.js app router pages
│   │   ├── components/       # React components
│   │   ├── lib/              # Utility functions
│   │   └── hooks/            # Custom React hooks
│   ├── public/               # Static assets
│   ├── styles/               # Global styles
│   └── package.json          # Frontend dependencies
├── src/                       # Backend source code
│   └── phase2/                # Phase II backend
│       ├── api/              # API route definitions
│       ├── models/           # Data models (SQLModel)
│       ├── repository/       # Database access layer
│       ├── services/         # Business logic
│       ├── utils/            # Utility functions
│       ├── database.py       # Database configuration
│       └── main.py           # FastAPI application
├── .env.example              # Environment variables template
├── .gitignore                # Git ignore rules
├── requirements.txt          # Python dependencies
├── pyproject.toml            # Python project configuration
├── README.md                 # This file
└── vercel.json               # Vercel deployment configuration
```

## 🧪 Running Tests

### Backend Tests
```bash
cd src
python -m pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🚀 Deployment

### Backend (to Vercel/Render/DigitalOcean)
1. Set environment variables in your deployment platform
2. Deploy using platform-specific instructions

### Frontend (to Vercel/Netlify)
1. Set environment variables in your deployment platform
2. Deploy using platform-specific instructions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 🏆 Hackathon Compliance

This project fully complies with the Hackathon Phase II requirements:
- ✅ Spec-Driven Development: Complete specification documents in `/specs/`
- ✅ Full-Stack Implementation: Next.js frontend + FastAPI backend
- ✅ Authentication: JWT-based with user isolation
- ✅ CRUD Operations: All 5 basic todo features implemented
- ✅ Database Integration: SQLModel with PostgreSQL
- ✅ Modern Tech Stack: Next.js, FastAPI, TypeScript, Tailwind CSS
- ✅ Professional Structure: Spec-Kit Plus monorepo organization

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Support

If you have any questions or issues, please open an issue in the repository.