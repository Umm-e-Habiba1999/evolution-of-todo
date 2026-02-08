# Feature Specification: JWT Authentication

**Feature Branch**: `001-fastapi-rest-api`
**Created**: 2026-01-05
**Status**: Active
**Part of**: Phase II - FastAPI REST API

## Overview

This document defines the JWT (JSON Web Token) authentication system for the Todo API. Authentication is required for all todo operations.

## Token Structure

### Access Token

- **Type**: JWT (HS256 algorithm)
- **Payload**:
  ```json
  {
    "sub": user_id,
    "type": "access",
    "exp": expiration_timestamp
  }
  ```
- **Expiration**: 15 minutes
- **Purpose**: Authenticated API requests

### Refresh Token

- **Type**: JWT (HS256 algorithm)
- **Payload**:
  ```json
  {
    "sub": user_id,
    "type": "refresh",
    "exp": expiration_timestamp
  }
  ```
- **Expiration**: 7 days
- **Purpose**: Obtain new access token

## API Endpoints

### Register

`POST /api/auth/register`

**Request Body**:
```json
{
  "username": "string (3-50 chars, unique)",
  "email": "string (valid email format, unique)",
  "password": "string (min 6 chars)"
}
```

**Response** (201 Created):
```json
{
  "id": integer,
  "username": "string",
  "email": "string"
}
```

**Errors**:
- 409: Username or email already exists
- 422: Validation error (invalid email, short password, etc.)

### Login

`POST /api/auth/login`

**Request Body**:
```json
{
  "username_or_email": "string",
  "password": "string"
}
```

**Response** (200 OK):
```json
{
  "access_token": "string",
  "refresh_token": "string",
  "token_type": "bearer",
  "expires_in": 900
}
```

**Errors**:
- 401: Invalid credentials

### Refresh

`POST /api/auth/refresh`

**Request Body**:
```json
{
  "refresh_token": "string"
}
```

**Response** (200 OK):
```json
{
  "access_token": "string",
  "token_type": "bearer",
  "expires_in": 900
}
```

**Errors**:
- 401: Invalid or expired refresh token

### Logout

`POST /api/auth/logout`

**Request Body**:
```json
{
  "refresh_token": "string"
}
```

**Response** (200 OK):
```json
{
  "message": "Successfully logged out"
}
```

**Note**: Logout is client-side token removal. Server-side revocation is out of scope.

## Security Measures

- Passwords hashed with bcrypt (work factor 12)
- JWT signed with HS256 algorithm
- Access tokens short-lived (15 minutes)
- Refresh tokens longer-lived (7 days)
- No sensitive data in tokens

## Dependencies

- `python-jose[cryptography]`: JWT encoding/decoding
- `passlib[bcrypt]`: Password hashing
