from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import json
import os

app = FastAPI(title="Todo App")

# CORS for production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Environment variables with defaults
TASKS_FILE = os.environ.get("TASKS_FILE", "tasks.json")
DATA_DIR = os.environ.get("DATA_DIR", "/app/data")

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)
TASKS_PATH = os.path.join(DATA_DIR, "tasks.json")

class Task(BaseModel):
    title: str
    completed: bool = False
    priority: str = "medium"
    due_date: Optional[str] = None
    tags: List[str] = []

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[str] = None
    due_date: Optional[str] = None
    tags: Optional[List[str]] = None

def load_tasks():
    if os.path.exists(TASKS_PATH):
        try:
            with open(TASKS_PATH, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []

def save_tasks(tasks):
    with open(TASKS_PATH, "w") as f:
        json.dump(tasks, f, indent=2)

@app.get("/")
async def read_root():
    with open("static/index.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.get("/api/tasks", response_model=List[dict])
async def get_tasks():
    return load_tasks()

@app.post("/api/tasks", response_model=dict)
async def create_task(task: Task):
    tasks = load_tasks()
    task_dict = task.model_dump()
    task_dict["id"] = len(tasks) + 1
    tasks.append(task_dict)
    save_tasks(tasks)
    return task_dict

@app.put("/api/tasks/{task_id}", response_model=dict)
async def update_task(task_id: int, task_update: TaskUpdate):
    tasks = load_tasks()
    for i, task in enumerate(tasks):
        if task.get("id") == task_id:
            update_data = task_update.model_dump(exclude_unset=True)
            tasks[i].update(update_data)
            save_tasks(tasks)
            return tasks[i]
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/api/tasks/{task_id}")
async def delete_task(task_id: int):
    tasks = load_tasks()
    for i, task in enumerate(tasks):
        if task.get("id") == task_id:
            tasks.pop(i)
            save_tasks(tasks)
            return {"message": "Task deleted"}
    raise HTTPException(status_code=404, detail="Task not found")

@app.post("/api/tasks/{task_id}/toggle")
async def toggle_task(task_id: int):
    tasks = load_tasks()
    for i, task in enumerate(tasks):
        if task.get("id") == task_id:
            tasks[i]["completed"] = not tasks[i].get("completed", False)
            save_tasks(tasks)
            return tasks[i]
    raise HTTPException(status_code=404, detail="Task not found")

class ReorderRequest(BaseModel):
    task_ids: List[int]

@app.post("/api/tasks/reorder")
async def reorder_tasks(request: ReorderRequest):
    tasks = load_tasks()
    task_dict = {task["id"]: task for task in tasks}
    reordered = [task_dict[task_id] for task_id in request.task_ids if task_id in task_dict]
    save_tasks(reordered)
    return {"message": "Tasks reordered"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
