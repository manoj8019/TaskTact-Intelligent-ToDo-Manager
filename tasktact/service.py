from tasktact.database import get_connection
from tasktact.models import Task

def all_tasks():
    with get_connection() as db:
        rows = db.execute("SELECT * FROM tasks ORDER BY id").fetchall()
    return [Task.from_row(row) for row in rows]

def add_task(**data):
    if data.get("deadline"):
        data["deadline"] = data["deadline"].isoformat()
    columns = list(data.keys())
    placeholders = ", ".join("?" for _ in columns)
    sql = f"INSERT INTO tasks ({', '.join(columns)}) VALUES ({placeholders})"
    with get_connection() as db:
        cursor = db.execute(sql, [data[k] for k in columns])
        task_id = cursor.lastrowid
    return next(t for t in all_tasks() if t.id == task_id)

def get_task(task_id):
    with get_connection() as db:
        row = db.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    return Task.from_row(row) if row else None

def update_task(task_id, **changes):
    if changes.get("deadline"):
        changes["deadline"] = changes["deadline"].isoformat()
    if not changes:
        return False
    assignments = ", ".join(f"{key} = ?" for key in changes)
    with get_connection() as db:
        cursor = db.execute(f"UPDATE tasks SET {assignments} WHERE id = ?",
                            [*changes.values(), task_id])
        return cursor.rowcount > 0

def delete_task(task_id):
    with get_connection() as db:
        cursor = db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        return cursor.rowcount > 0

def complete_task(task_id):
    with get_connection() as db:
        cursor = db.execute("""
            UPDATE tasks SET status = 'Completed', completed_at = CURRENT_TIMESTAMP
            WHERE id = ? AND status != 'Completed'
        """, (task_id,))
        return cursor.rowcount > 0
