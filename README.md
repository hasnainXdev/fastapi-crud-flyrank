# FastAPI CRUD Task API

A simple CRUD Task API built with FastAPI using in-memory storage.

## Run

```bash
uv run uvicorn main:app --reload
```

Server starts at `http://127.0.0.1:8000`.

## Endpoints

| Method | Path            | Description        |
| ------ | --------------- | ------------------ |
| GET    | `/`             | API info           |
| GET    | `/health`       | Health check       |
| GET    | `/tasks`        | List all tasks     |
| GET    | `/tasks/{id}`   | Get a task         |
| POST   | `/tasks`        | Create a task      |
| PUT    | `/tasks/{id}`   | Update a task      |
| DELETE | `/tasks/{id}`   | Delete a task      |

## Swagger

Interactive API docs at [`/docs`](http://127.0.0.1:8000/docs).

## Example

```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy milk"}'
```
