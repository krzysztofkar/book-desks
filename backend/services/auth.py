from typing import Optional

from fastapi import HTTPException

DEMO_USER = {
    "username": "admin",
    "fullName": "Administrator Biura",
    "role": "Admin",
}
VALID_TOKEN = "demo-token-admin-227682"


def login(username: str, password: str) -> dict:
    if username == "admin" and password == "admin123":
        return {"token": VALID_TOKEN, "user": DEMO_USER}
    raise HTTPException(status_code=401, detail="Nieprawidłowy login lub hasło")


def is_valid_token(authorization: Optional[str]) -> bool:
    return authorization == f"Bearer {VALID_TOKEN}"
