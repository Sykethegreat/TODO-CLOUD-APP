from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# temporary local "database"
tasks = []

class Task(BaseModel):
    id: int
    title: str
    completed: bool = False

@app.get("/")
def home():
    return {"message": "Welcome to your To-Do Cloud API"}

@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return {"message": "Task added", "task": task}

@app.get("/tasks")
def get_tasks():
    return tasks
