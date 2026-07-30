from fastapi import FastAPI, HTTPException

app = FastAPI()

tasks_db = [
    {"id": 1, "title": "Buy groceries", "done": False},
    {"id": 2, "title": "Read a book", "done": True},
    {"id": 3, "title": "Write code", "done": False},
]


@app.get("/", summary="Root", description="Returns API information and available endpoints")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"],
    }


@app.get("/health", summary="Health check", description="Returns the health status of the API")
def health():
    return {"status": "ok"}


@app.get("/tasks", summary="List all tasks", description="Returns all tasks in the database")
def get_tasks():
    return tasks_db


@app.get("/tasks/{task_id}", summary="Get a task", description="Returns a single task by ID")
def get_task(task_id: int):
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail={"error": f"Task {task_id} not found"})
