import sqlite3

from fastapi import APIRouter, Depends

from dependencies import get_db, require_auth
from schemas.employee import DeskUpdate, Employee
from services import employee as employee_service

router = APIRouter(prefix="/employees", tags=["employees"], dependencies=[Depends(require_auth)])


@router.get("", response_model=list[Employee])
def get_employees(conn: sqlite3.Connection = Depends(get_db)):
    return employee_service.list_employees(conn)


@router.put("/{employee_id}/desk", response_model=Employee)
def assign_desk(employee_id: int, body: DeskUpdate, conn: sqlite3.Connection = Depends(get_db)):
    return employee_service.assign_desk(conn, employee_id, body.deskId)
