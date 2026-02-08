# Architecture Specification: Phase II - Full-Stack Todo Application

## Architecture Overview

The Phase II Todo application follows a modern full-stack architecture with clear separation of concerns between frontend and backend components.

## System Architecture

```
┌─────────────────┐    HTTP/HTTPS     ┌──────────────────┐
│   Frontend      │ ◄───────────────► │    Backend       │
│ (Next.js/React) │                   │  (FastAPI/SQL)   │
└─────────────────┘                   └──────────────────┘
        │                                        │
        ▼                                        ▼
┌─────────────────┐                   ┌──────────────────┐
│   Browser/      │                   │ PostgreSQL DB    │
│   Web Client    │                   │ (Neon Serverless)│
└─────────────────┘                   └──────────────────┘
```

## Component Architecture

### Frontend Architecture
```
┌─────────────────────────────────────┐
│            Frontend Layer           │
├─────────────────────────────────────┤
│ • Next.js App Router                │
│ • React Components                  │
│ • TypeScript Type Safety            │
│ • Tailwind CSS Styling              │
│ • Client-Side State Management      │
│ • JWT Token Storage & Management    │
└─────────────────────────────────────┘
```

### Backend Architecture
```
┌─────────────────────────────────────┐
│            Backend Layer            │
├─────────────────────────────────────┤
│ • FastAPI Application               │
│ • API Route Definitions             │
│ • Authentication Service            │
│ • Business Logic Layer              │
│ • Data Access Layer (Repository)    │
│ • SQLModel ORM Layer                │
│ • JWT Token Management              │
└─────────────────────────────────────┘
```

## Layer Architecture (Backend)

### API Layer
- `/api/auth/` - Authentication endpoints
- `/api/{user_id}/tasks/` - Task management endpoints
- Request/response validation with Pydantic
- JWT token verification middleware

### Service Layer
- Authentication service (register, login, token refresh)
- Business logic encapsulation
- User validation and authorization

### Repository Layer
- Data access operations
- SQLModel query execution
- Database transaction management
- User isolation enforcement

### Model Layer
- SQLModel database models
- Pydantic request/response schemas
- Data validation rules

## Security Architecture

### Authentication Flow
1. User registers/login via frontend
2. Backend creates JWT tokens
3. Frontend stores tokens in localStorage
4. All subsequent requests include Authorization header
5. Backend verifies JWT tokens on each request
6. User ID extracted from token for data isolation

### Authorization Model
- JWT Bearer token required for all endpoints
- User ID from token must match URL parameter
- Database queries filtered by user_id
- No cross-user data access possible

## Data Flow

### Task Creation Flow
```
Frontend POST /api/{user_id}/tasks
         │
         ▼
Backend verifies JWT token
         │
         ▼
Extract user_id from token
         │
         ▼
Validate user_id matches URL
         │
         ▼
Create task with user_id
         │
         ▼
Return created task
```

### Task Access Flow
```
Frontend GET /api/{user_id}/tasks/{task_id}
         │
         ▼
Backend verifies JWT token
         │
         ▼
Extract user_id from token
         │
         ▼
Validate user_id matches URL
         │
         ▼
Query task WHERE user_id = token_user_id
         │
         ▼
Return task or 404
```

## Technology Stack

### Frontend Technologies
- **Next.js 14**: React framework with App Router
- **TypeScript**: Type-safe JavaScript
- **Tailwind CSS**: Utility-first styling
- **React**: Component-based UI

### Backend Technologies
- **FastAPI**: Modern Python web framework
- **SQLModel**: SQL database library
- **Pydantic**: Data validation
- **python-jose**: JWT implementation
- **bcrypt**: Password hashing

### Database
- **PostgreSQL**: Relational database
- **Neon**: Serverless PostgreSQL hosting

## Deployment Architecture

### Frontend Deployment
- Static site generation or server-side rendering
- CDN distribution for global access
- Environment-based API endpoint configuration

### Backend Deployment
- Containerized or serverless deployment
- Environment-based database configuration
- SSL/TLS termination at edge
- Load balancing for scalability

## Error Handling Architecture

### Client-Side Error Handling
- Network error detection
- Token expiration handling
- User-friendly error messages
- Graceful degradation

### Server-Side Error Handling
- HTTP status code compliance
- Standardized error response format
- Proper exception handling
- Security-aware error messages

## Scalability Considerations

### Current Implementation
- Single database instance
- Stateless API server
- JWT tokens for session management

### Future Scalability
- Database read replicas
- API server clustering
- Redis for session storage
- CDN for static assets