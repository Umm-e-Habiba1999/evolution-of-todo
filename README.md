# Evolution of Todo - Phase II: FastAPI REST API

A clean, spec-driven REST API for todo management built with FastAPI and Python.

## 🚀 Live Demo

**Phase II REST API**: [Deployed on Vercel](#) *(Add URL after deployment)*

**Interactive API Docs**: [Swagger UI](#) *(Add URL after deployment)*

## ✨ Features

- ✅ Full CRUD operations for todos
- ✅ RESTful API design
- ✅ In-memory storage (server restart clears data)
- ✅ JSON request/response format
- ✅ Pydantic validation
- ✅ CORS enabled for web clients
- ✅ Automatic OpenAPI documentation
- ✅ Proper HTTP status codes (201, 200, 204, 404, 422, 500)

## 📋 API Endpoints

### Create Todo
```bash
POST /api/todos
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}

Response: 201 Created
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "incomplete"
}
```

### List All Todos
```bash
GET /api/todos

Response: 200 OK
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "status": "incomplete"
  }
]
```

### Get Single Todo
```bash
GET /api/todos/{id}

Response: 200 OK
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "incomplete"
}
```

### Update Todo (Full Replace)
```bash
PUT /api/todos/{id}
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread, butter",
  "status": "complete"
}

Response: 200 OK
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread, butter",
  "status": "complete"
}
```

### Partial Update Todo
```bash
PATCH /api/todos/{id}
Content-Type: application/json

{
  "status": "complete"
}

Response: 200 OK
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "complete"
}
```

### Delete Todo
```bash
DELETE /api/todos/{id}

Response: 204 No Content
```

## 🏃‍♂️ Local Development

### Prerequisites
- Python 3.13+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd evolution-of-todo
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server**
   ```bash
   cd src
   uvicorn phase2.main:app --reload --host 0.0.0.0 --port 8000
   ```

4. **Access API documentation**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc
   - OpenAPI JSON: http://localhost:8000/openapi.json

## 🧪 Testing with cURL

```bash
# Create a todo
curl -X POST http://localhost:8000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Task","description":"Test Description"}'

# List all todos
curl http://localhost:8000/api/todos

# Get single todo
curl http://localhost:8000/api/todos/1

# Update status
curl -X PATCH http://localhost:8000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"status":"complete"}'

# Delete todo
curl -X DELETE http://localhost:8000/api/todos/1
```

## 🏗️ Project Structure

```
evolution-of-todo/
├── src/
│   ├── phase1/           # Phase I: Console CLI App
│   └── phase2/           # Phase II: FastAPI REST API
│       ├── api/           # API endpoints
│       │   └── todos.py
│       ├── models/        # Pydantic schemas & domain models
│       │   ├── todo.py
│       │   └── schemas.py
│       ├── repository/    # Data access layer
│       │   └── todo_repository.py
│       ├── utils/         # Utilities
│       │   └── errors.py
│       └── main.py       # FastAPI application
├── specs/                # Feature specifications
│   ├── phase-i/
│   └── 001-fastapi-rest-api/
├── requirements.txt       # Python dependencies
├── vercel.json          # Vercel deployment config
└── api/
    └── index.py         # Vercel entry point
```

## 📊 Data Model

| Field       | Type    | Constraints          | Default      |
|-------------|---------|----------------------|--------------|
| id          | integer | unique, sequential   | auto-assigned|
| title       | string  | 1-100 characters    | required     |
| description | string  | 1-280 characters    | required     |
| status      | enum    | "complete" or "incomplete" | "incomplete" |

## 🚀 Deployment

### Vercel

1. **Install Vercel CLI**
   ```bash
   npm i -g vercel
   ```

2. **Deploy**
   ```bash
   vercel
   ```

3. **Add environment variables** (if needed)
   ```bash
   vercel env add PORT production
   ```

### Manual Python Deployment

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
cd src
gunicorn phase2.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
```

## 📖 API Documentation

Interactive documentation is automatically generated and available at:
- **Swagger UI**: `/docs`
- **ReDoc**: `/redoc`
- **OpenAPI Spec**: `/openapi.json`

## 🎯 Status Codes

| Code | Meaning                | When Returned                      |
|------|------------------------|-----------------------------------|
| 200  | OK                     | Successful GET, PUT, PATCH        |
| 201  | Created                | Successful POST (create)           |
| 204  | No Content             | Successful DELETE                 |
| 404  | Not Found              | Resource not found                |
| 422  | Unprocessable Entity   | Validation error                  |
| 500  | Internal Server Error  | Server error                      |

## 🔒 Constraints & Limitations

- **In-memory storage only** - Data is lost on server restart
- **No authentication** - Public API (Phase II)
- **No persistence** - No database or file storage
- **Single user** - No multi-user support (Phase II)
- **No pagination** - All todos returned at once

These constraints are intentional per Phase II specification. Future phases will add:
- Phase III: Multiple lists & categorization
- Phase IV: Web client frontend
- Phase V+: Database persistence, authentication, etc.

## 🧑‍💻 Tech Stack

- **FastAPI** - Modern, fast web framework
- **Pydantic** - Data validation using Python type hints
- **Uvicorn** - ASGI server
- **Python 3.13+** - Programming language

## 📝 Development Philosophy

This project follows **Spec-Driven Development (SDD)**:

1. **Specification First** - Features defined in `specs/` before code
2. **Clean Architecture** - Separation of concerns (API, Models, Repository)
3. **Testable Design** - Each component independently testable
4. **Incremental Phases** - Each phase delivers complete, working features

## 🤝 Contributing

This is a learning project demonstrating spec-driven development. Contributions welcome!

## 📄 License

MIT License - Feel free to use this as a learning resource.

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [REST API Design Best Practices](https://restfulapi.net/)

## 📧 Support

For questions or issues, please open an issue in the repository.

---

**Built with ❤️ using Spec-Driven Development**
