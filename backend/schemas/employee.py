from typing import Optional

from pydantic import BaseModel


class Employee(BaseModel):
    id: int
    name: str
    department: str
    deskId: Optional[str] = None


class DeskUpdate(BaseModel):
    deskId: Optional[str] = None
