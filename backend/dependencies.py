import sqlite3
from typing import Iterator, Optional

from fastapi import Header, HTTPException

from database import connect
from services.auth import DEMO_USER, is_valid_token


def get_db() -> Iterator[sqlite3.Connection]:
    conn = connect()
    try:
        yield conn
    finally:
        conn.close()


def require_auth(authorization: Optional[str] = Header(default=None)) -> dict:
    if not is_valid_token(authorization):
        raise HTTPException(status_code=401, detail="Brak lub nieprawidłowy token")
    return DEMO_USER
