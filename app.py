
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

# Task Model
class Task(BaseModel):
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"] = "pending"


# Update Model
class TaskUpdate(BaseModel):
    status: Literal["pending", "in_progress", "completed"]


# Temporary Database
tasks = {}
next_id = 1


# HOME
@app.get("/")
def home():
    return {"message": "Welcome to Task Management API"}


# CREATE TASK
@app.post("/tasks")
def create_task(task: Task):
    global next_id

    tasks[next_id] = task.model_dump()

    result = {
        "message": "Task created successfully",
        "task_id": next_id,
        "task_details": tasks[next_id]
    }

    next_id += 1
    return result


# VIEW ALL TASKS
@app.get("/tasks")
def get_all_tasks():
    return tasks


# SEARCH TASK BY ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    return {
        "task_id": task_id,
        "task_details": tasks[task_id]
    }


# UPDATE TASK STATUS
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):

    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    tasks[task_id]["status"] = task.status

    return {
        "message": "Task updated successfully",
        "task_id": task_id,
        "task_details": tasks[task_id]
    }


# DELETE TASK
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    del tasks[task_id]

    return {
        "message": "Task deleted successfully",
        "task_id": task_id
    }
