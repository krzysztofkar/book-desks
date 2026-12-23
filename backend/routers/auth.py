from fastapi import APIRouter, Depends

from dependencies import require_auth
from schemas.auth import LoginRequest, LoginResponse, User
from services import auth as auth_service

router = APIRouter(tags=["auth"])


@router.post("/login", response_model=LoginResponse)
def login(body: LoginRequest):
    return auth_service.login(body.username, body.password)


@router.get("/me", response_model=User)
def get_me(user: dict = Depends(require_auth)):
    return user
