# Phase II REST API Documentation

Complete API reference for the Todo REST API.

## Base URL

**Local**: `http://localhost:8000`
**Production**: `https://your-app.vercel.app`

## Authentication

Currently **no authentication** required (Phase II).

## Common Headers

```
Content-Type: application/json
```

---

## Endpoints

### 1. Create Todo

Creates a new todo item.

**Endpoint**: `POST /api/todos`

**Request Body**:
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "incomplete"
}
```

**Validation Rules**:
- `title`: Required, 1-100 characters
- `description`: Required, 1-280 characters
- `status`: Auto-set to "incomplete"

**Error Responses**:
- `422 Unprocessable Entity`: Invalid or missing required fields
  ```json
  {
    "detail": "Input validation error: title is required"
  }
  ```

---

### 2. List All Todos

Retrieves all todos in the system.

**Endpoint**: `GET /api/todos`

**Response** (200 OK):
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "status": "incomplete"
  },
  {
    "id": 2,
    "title": "Learn Python",
    "description": "Complete Python tutorial",
    "status": "complete"
  }
]
```

**Special Cases**:
- Empty array `[]` when no todos exist

---

### 3. Get Single Todo

Retrieves a specific todo by ID.

**Endpoint**: `GET /api/todos/{id}`

**URL Parameters**:
- `id` (path parameter): Todo ID (integer)

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "incomplete"
}
```

**Error Responses**:
- `404 Not Found`: Todo with given ID doesn't exist
  ```json
  {
    "detail": "Todo with ID 999 not found"
  }
  ```

---

### 4. Update Todo (Full Replace)

Replaces entire todo with new data.

**Endpoint**: `PUT /api/todos/{id}`

**URL Parameters**:
- `id` (path parameter): Todo ID (integer)

**Request Body** (all fields required):
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread, butter",
  "status": "complete"
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread, butter",
  "status": "complete"
}
```

**Validation Rules**:
- `title`: Required, 1-100 characters
- `description`: Required, 1-280 characters
- `status`: Required, must be "complete" or "incomplete"

**Error Responses**:
- `404 Not Found`: Todo with given ID doesn't exist
- `422 Unprocessable Entity`: Invalid data

---

### 5. Partial Update Todo

Updates specific fields of a todo.

**Endpoint**: `PATCH /api/todos/{id}`

**URL Parameters**:
- `id` (path parameter): Todo ID (integer)

**Request Body** (any combination of fields):
```json
{
  "title": "Buy groceries UPDATED"
}
```

OR

```json
{
  "status": "complete"
}
```

OR

```json
{
  "description": "New description",
  "status": "incomplete"
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "Buy groceries UPDATED",
  "description": "Milk, eggs, bread",
  "status": "incomplete"
}
```

**Validation Rules**:
- All fields are optional
- Only provided fields are updated
- Unchanged fields retain their values

**Error Responses**:
- `404 Not Found`: Todo with given ID doesn't exist
- `422 Unprocessable Entity`: Invalid data for provided fields

---

### 6. Delete Todo

Removes a todo permanently.

**Endpoint**: `DELETE /api/todos/{id}`

**URL Parameters**:
- `id` (path parameter): Todo ID (integer)

**Response** (204 No Content):
- Empty body

**Error Responses**:
- `404 Not Found`: Todo with given ID doesn't exist
  ```json
  {
    "detail": "Todo with ID 999 not found"
  }
  ```

---

## Data Model

### Todo Object

```typescript
{
  id: number;           // Unique identifier (auto-generated)
  title: string;        // 1-100 characters
  description: string;  // 1-280 characters
  status: "complete" | "incomplete";  // Enum
}
```

### Field Constraints

| Field       | Type    | Min | Max | Required | Default     |
|-------------|---------|-----|-----|----------|-------------|
| id          | integer | 1   | -   | No       | Auto-assigned|
| title       | string  | 1   | 100 | Yes      | -           |
| description | string  | 1   | 280 | Yes      | -           |
| status      | enum    | -   | -   | No       | "incomplete" |

---

## Status Code Reference

| Code | Status                | Description                         |
|------|-----------------------|-------------------------------------|
| 200  | OK                    | Successful GET, PUT, PATCH         |
| 201  | Created               | Resource created successfully       |
| 204  | No Content            | Successful DELETE (no body)        |
| 400  | Bad Request           | Invalid request format             |
| 404  | Not Found             | Resource not found                 |
| 422  | Unprocessable Entity  | Validation error                   |
| 500  | Internal Server Error | Unexpected server error            |

---

## Error Response Format

All errors follow this format:

```json
{
  "detail": "Human-readable error message"
}
```

**Example Errors**:

```json
{
  "detail": "Todo with ID 999 not found"
}
```

```json
{
  "detail": "Input validation error: title is required"
}
```

---

## Usage Examples

### cURL

```bash
# Create
curl -X POST http://localhost:8000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}'

# List
curl http://localhost:8000/api/todos

# Get one
curl http://localhost:8000/api/todos/1

# Update (PUT)
curl -X PUT http://localhost:8000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread","status":"complete"}'

# Update (PATCH)
curl -X PATCH http://localhost:8000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"status":"incomplete"}'

# Delete
curl -X DELETE http://localhost:8000/api/todos/1
```

### JavaScript (fetch)

```javascript
// Create
fetch('http://localhost:8000/api/todos', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    title: 'Buy groceries',
    description: 'Milk, eggs, bread'
  })
})
.then(r => r.json())
.then(data => console.log(data));

// List
fetch('http://localhost:8000/api/todos')
.then(r => r.json())
.then(todos => console.log(todos));

// Get one
fetch('http://localhost:8000/api/todos/1')
.then(r => r.json())
.then(todo => console.log(todo));

// Update status
fetch('http://localhost:8000/api/todos/1', {
  method: 'PATCH',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ status: 'complete' })
})
.then(r => r.json())
.then(todo => console.log(todo));

// Delete
fetch('http://localhost:8000/api/todos/1', {
  method: 'DELETE'
})
.then(() => console.log('Deleted'));
```

### Python (requests)

```python
import requests

base_url = 'http://localhost:8000/api/todos'

# Create
response = requests.post(base_url, json={
    'title': 'Buy groceries',
    'description': 'Milk, eggs, bread'
})
todo = response.json()

# List
response = requests.get(base_url)
todos = response.json()

# Get one
response = requests.get(f'{base_url}/1')
todo = response.json()

# Update status
response = requests.patch(f'{base_url}/1', json={'status': 'complete'})
todo = response.json()

# Delete
response = requests.delete(f'{base_url}/1')
print(f'Status: {response.status_code}')
```

---

## Interactive Documentation

When running locally, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

These provide interactive testing interfaces directly in your browser.

---

## Rate Limiting

Currently **no rate limiting** (Phase II).

## CORS

**Enabled** for all origins (`*`) in Phase II for development.

---

## Pagination

**Not implemented** in Phase II (all todos returned at once).

Coming in Phase III+.

---

## Searching/Filtering

**Not implemented** in Phase II.

Coming in Phase III+.

---

## Support

For issues or questions, please visit the main repository.
