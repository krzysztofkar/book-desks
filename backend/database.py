import os
import sqlite3
from pathlib import Path

from models.employee import CREATE_TABLE as CREATE_EMPLOYEES
from utils.seed_db import seed

DB_PATH = Path(os.getenv("DB_PATH", Path(__file__).parent / "desk_booking.db"))


def connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    # FastAPI runs sync deps and endpoints in a threadpool, possibly on different threads.
    # Safe here: every request gets its own connection.
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = connect()
    try:
        with conn:
            conn.execute(CREATE_EMPLOYEES)
            seed(conn)
    finally:
        conn.close()
