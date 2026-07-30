# FastAPI CRUD Task API

A minimal CRUD Task API built with FastAPI using in-memory storage.

## Run

```bash
uv run uvicorn main:app --reload
```

Server starts at `http://127.0.0.1:8000`.

## Endpoints

| Method | Path          | Description   |
|--------|---------------|---------------|
| GET    | `/`           | API info      |
| GET    | `/health`     | Health check  |
| GET    | `/tasks`      | List tasks    |
| GET    | `/tasks/{id}` | Get task      |
| POST   | `/tasks`      | Create task   |
| PUT    | `/tasks/{id}` | Update task   |
| DELETE | `/tasks/{id}` | Delete task   |

## Swagger

Interactive docs at [`/docs`](http://127.0.0.1:8000/docs).

## Example

```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy milk"}'
```
