import sqlite3
import json
from pathlib import Path
from contextlib import closing


DB_PATH = Path(__file__).resolve().parent / "tasks.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with closing(get_connection()) as connection, connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                deadline TEXT,
                requirements TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_task(title, deadline, requirements):
    with closing(get_connection()) as connection, connection:
        cursor = connection.execute("""
            INSERT INTO tasks (title, deadline, requirements)
            VALUES (?, ?, ?)
        """, (
            title,
            deadline,
            json.dumps(requirements)
        ))

        return cursor.lastrowid


def get_tasks():
    with closing(get_connection()) as connection:
        rows = connection.execute("""
            SELECT * FROM tasks
            ORDER BY completed ASC, id DESC
        """).fetchall()

    tasks = []

    for row in rows:
        task = dict(row)
        task["requirements"] = json.loads(task["requirements"])
        task["completed"] = bool(task["completed"])
        tasks.append(task)

    return tasks


def update_task(task_id, title, deadline, requirements):
    with closing(get_connection()) as connection, connection:
        cursor = connection.execute("""
            UPDATE tasks
            SET title = ?, deadline = ?, requirements = ?
            WHERE id = ?
        """, (
            title,
            deadline,
            json.dumps(requirements),
            task_id
        ))

        return cursor.rowcount > 0


def set_completed(task_id, completed):
    with closing(get_connection()) as connection, connection:
        cursor = connection.execute("""
            UPDATE tasks
            SET completed = ?
            WHERE id = ?
        """, (int(completed), task_id))

        return cursor.rowcount > 0


def delete_task(task_id):
    with closing(get_connection()) as connection, connection:
        cursor = connection.execute("""
            DELETE FROM tasks
            WHERE id = ?
        """, (task_id,))

        return cursor.rowcount > 0
