import sqlite3
from typing import Optional

from fastapi import HTTPException

COLUMNS = "id, name, department, deskId"


def list_employees(conn: sqlite3.Connection) -> list[dict]:
    rows = conn.execute(f"SELECT {COLUMNS} FROM employees ORDER BY id").fetchall()
    return [dict(row) for row in rows]


def assign_desk(conn: sqlite3.Connection, employee_id: int, desk_id: Optional[str]) -> dict:
    with conn:  # commit on success, rollback on exception
        if not conn.execute("SELECT id FROM employees WHERE id = ?", (employee_id,)).fetchone():
            raise HTTPException(status_code=404, detail="Nie znaleziono pracownika")
        try:
            conn.execute("UPDATE employees SET deskId = ? WHERE id = ?", (desk_id, employee_id))
        except sqlite3.IntegrityError:
            raise HTTPException(status_code=409, detail="To biurko jest już zajęte")
        row = conn.execute(f"SELECT {COLUMNS} FROM employees WHERE id = ?", (employee_id,)).fetchone()
    return dict(row)
