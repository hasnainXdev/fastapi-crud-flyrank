# FastAPI CRUD Task API

A minimal CRUD (Create, Read, Update, Delete) Task API built with **FastAPI** using **in-memory storage**. No database required.

## Tech Stack

- **Python 3.14+**
- **FastAPI** – modern web framework
- **Pydantic** – data validation
- **Uvicorn** – ASGI server
- **Swagger** – interactive API docs (built-in)

## Features

- Full CRUD operations for tasks
- Input validation (title required, non-empty, whitespace-trimmed)
- Correct HTTP status codes (`200`, `201`, `204`, `400`, `404`)
- Partial updates via `PUT`
- Interactive Swagger documentation at `/docs`
- Clean, minimal code — no repository pattern, no service layer, no database

## Quick Start

```bash
# Install dependencies
uv sync

# Run the server
uv run uvicorn main:app --reload
```

Server starts at `http://127.0.0.1:8000`.

## API Reference

### Info & Health

| Method | Path        | Status | Description        |
|--------|-------------|--------|--------------------|
| GET    | `/`         | 200    | API name & version |
| GET    | `/health`   | 200    | Health check       |

### Tasks

| Method | Path            | Status | Description                      |
|--------|-----------------|--------|----------------------------------|
| GET    | `/tasks`        | 200    | List all tasks                   |
| GET    | `/tasks/{id}`   | 200    | Get a single task by ID          |
| GET    | `/tasks/{id}`   | 404    | Task not found                   |
| POST   | `/tasks`        | 201    | Create a new task                |
| POST   | `/tasks`        | 400    | Invalid input (missing/empty title) |
| PUT    | `/tasks/{id}`   | 200    | Update task (title and/or done)  |
| PUT    | `/tasks/{id}`   | 400    | Invalid input                    |
| PUT    | `/tasks/{id}`   | 404    | Task not found                   |
| DELETE | `/tasks/{id}`   | 204    | Delete task (no response body)   |
| DELETE | `/tasks/{id}`   | 404    | Task not found                   |

## Examples

```bash
# Create a task
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy milk"}'

# List all tasks
curl http://127.0.0.1:8000/tasks

# Get a single task
curl http://127.0.0.1:8000/tasks/1

# Update a task (full or partial)
curl -X PUT http://127.0.0.1:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy eggs", "done": true}'

# Delete a task
curl -X DELETE http://127.0.0.1:8000/tasks/1
```

## Swagger

Interactive API documentation is available at [`/docs`](http://127.0.0.1:8000/docs) (FastAPI's built-in Swagger UI).

## Validation Rules

| Input                         | Behaviour                        |
|-------------------------------|----------------------------------|
| Missing `title` field         | `400` – "Title is required"      |
| Empty string `""`             | `400` – "Title is required"      |
| Whitespace-only `"   "`       | `400` – "Title is required"      |
| Valid title                   | Trims whitespace, creates/updates|

## Project Structure

```
.
├── main.py          # FastAPI app with all endpoints
├── pyproject.toml   # Project metadata & dependencies
├── requirements.txt # Dependency list (legacy)
├── README.md        # This file
├── .gitignore       # Git ignore rules
├── .python-version  # Python version pin
└── uv.lock          # Locked dependencies
```
