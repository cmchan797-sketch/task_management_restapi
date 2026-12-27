from fastapi import FastAPI, HTTPException, status
from database import get_connection, create_table
from schemas import TaskCreate, TaskUpdate
app = FastAPI(title="Task Management API")
@app.on_event("startup")
def startup():
    create_table()
@app.get("/")
def home():
    return {"message": "Welcome to Task Management API"}
@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    with get_connection() as con:
        cur = con.execute(
            "INSERT INTO tasks (title, description, completed) VALUES (?, ?, ?)",
            (task.title, task.description, int(task.completed)))
        task_id = cur.lastrowid
        row = con.execute("SELECT * FROM tasks WHERE id = ?",
                          (task_id,)).fetchone()
    return dict(row)
@app.get("/tasks")
def get_tasks():
    with get_connection() as con:
        rows = con.execute("SELECT * FROM tasks ORDER BY id").fetchall()
    return [dict(row) for row in rows]
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    with get_connection() as con:
        row = con.execute("SELECT * FROM tasks WHERE id = ?",
                          (task_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return dict(row)
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    with get_connection() as con:
        cur = con.execute(
            """UPDATE tasks SET title = ?, description = ?, completed = ?
               WHERE id = ?""",
            (task.title, task.description, int(task.completed), task_id))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")
        row = con.execute("SELECT * FROM tasks WHERE id = ?",
                          (task_id,)).fetchone()
    return dict(row)
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    with get_connection() as con:
        cur = con.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}