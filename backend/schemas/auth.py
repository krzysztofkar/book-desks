from pydantic import BaseModel


class LoginRequest(BaseModel):
    username: str
    password: str


class User(BaseModel):
    username: str
    fullName: str
    role: str


class LoginResponse(BaseModel):
    token: str
    user: User
