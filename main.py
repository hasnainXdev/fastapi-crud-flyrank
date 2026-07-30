from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

tasks_db = [
    {"id": 1, "title": "Buy groceries", "done": False},
    {"id": 2, "title": "Read a book", "done": True},
    {"id": 3, "title": "Write code", "done": False},
]
next_id = 4


class TaskCreate(BaseModel):
    title: str | None = None


class TaskUpdate(BaseModel):
    title: str | None = None
    done: bool | None = None


@app.get("/", summary="Root", description="Returns API information and available endpoints")
def root():
    # Return API metadata and available endpoint paths
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"],
    }


@app.get("/health", summary="Health check", description="Returns the health status of the API")
def health():
    # Simple liveness probe
    return {"status": "ok"}


@app.get("/tasks", summary="List all tasks", description="Returns all tasks in the database")
def get_tasks():
    # Return the entire in-memory task list
    return tasks_db


@app.get("/tasks/{task_id}", summary="Get a task", description="Returns a single task by ID")
def get_task(task_id: int):
    # Find task by id or raise 404
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail={"error": f"Task {task_id} not found"})


@app.post("/tasks", summary="Create a task", description="Creates a new task", status_code=201)
def create_task(body: TaskCreate):
    # Validate, trim, and append a new task with auto-incremented id
    global next_id
    title = body.title.strip() if body.title else ""
    if not title:
        raise HTTPException(status_code=400, detail={"error": "Title is required"})
    task = {"id": next_id, "title": title, "done": False}
    tasks_db.append(task)
    next_id += 1
    return task


@app.put("/tasks/{task_id}", summary="Update a task", description="Updates an existing task by ID")
def update_task(task_id: int, body: TaskUpdate):
    # Find task, apply partial updates to title/done, then return
    for task in tasks_db:
        if task["id"] == task_id:
            if body.title is not None:
                title = body.title.strip() if body.title else ""
                if not title:
                    raise HTTPException(status_code=400, detail={"error": "Title is required"})
                task["title"] = title
            if body.done is not None:
                task["done"] = body.done
            return task
    raise HTTPException(status_code=404, detail={"error": f"Task {task_id} not found"})


@app.delete("/tasks/{task_id}", summary="Delete a task", description="Deletes a task by ID", status_code=204)
def delete_task(task_id: int):
    # Find task by id, remove from list, return empty 204
    for i, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db.pop(i)
            return
    raise HTTPException(status_code=404, detail={"error": f"Task {task_id} not found"})
