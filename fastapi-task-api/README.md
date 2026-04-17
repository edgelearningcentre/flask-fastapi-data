# Task Management API

A RESTful API for managing tasks built with FastAPI, SQLModel, and Pydantic.

## Features

- Create, read, update, and delete tasks
- Task prioritization (1-5 scale)
- Completion status tracking
- SQLite database with SQLModel ORM
- Automatic API documentation with Swagger UI
- Pagination support for task listing
- Filtering by completion status

## Project Structure

```
fastapi-task-api/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
└── app/
    ├── __init__.py
    ├── database/
    │   ├── __init__.py
    │   └── config.py       # Database configuration
    ├── models/
    │   ├── __init__.py
    │   └── task.py         # Task data models
    └── routes/
        ├── __init__.py
        └── tasks.py        # Task API endpoints
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd fastapi-task-api
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:
```bash
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

Start the development server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI Schema**: `http://localhost:8000/openapi.json`

## API Endpoints

### Tasks

- `GET /` - Health check
- `POST /api/tasks` - Create a new task
- `GET /api/tasks` - List all tasks (with optional filtering and pagination)
- `GET /api/tasks/{task_id}` - Get a specific task by ID
- `PUT /api/tasks/{task_id}` - Update a task
- `DELETE /api/tasks/{task_id}` - Delete a task

### Task Model

```json
{
  "id": "string",
  "title": "string",
  "description": "string (optional)",
  "priority": "integer (1-5)",
  "completed": "boolean",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### Example Requests

Create a task:
```bash
curl -X POST "http://localhost:8000/api/tasks" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Learn FastAPI",
       "description": "Study FastAPI framework",
       "priority": 3
     }'
```

Get all tasks:
```bash
curl -X GET "http://localhost:8000/api/tasks"
```

Get completed tasks only:
```bash
curl -X GET "http://localhost:8000/api/tasks?completed=true"
```

Update a task:
```bash
curl -X PUT "http://localhost:8000/api/tasks/{task_id}" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Updated Task Title",
       "description": "Updated description",
       "priority": 5,
       "completed": true
     }'
```

Delete a task:
```bash
curl -X DELETE "http://localhost:8000/api/tasks/{task_id}"
```

## Database

The application uses SQLite by default (`tasks.db`). To use a different database, set the `DATABASE_URL` environment variable:

```bash
export DATABASE_URL="postgresql://user:password@localhost/dbname"
```

## Development

### Running Tests

```bash
# Add your test commands here
pytest
```

### Code Formatting

```bash
# Add your formatting commands here
black .
isort .
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.