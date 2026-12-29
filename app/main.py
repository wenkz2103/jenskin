from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Jenkins Demo API",
    description="A small FastAPI project for learning GitHub and Jenkins CI.",
    version="1.0.0",
)

class TaskCreate(BaseModel):
    title: str

tasks: list[dict] = []
next_id = 1

@app.get("/")
def root():
    return {"message": "Hello from the Jenkins Demo API!asdasdasdsadasdasd"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/tasks")
def list_tasks():
    return tasks

@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    global next_id
    new_task = {"id": next_id, "title": task.title}
    tasks.append(new_task)
    next_id += 1
    return new_task

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")
