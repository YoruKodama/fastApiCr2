import uuid
from fastapi import FastAPI, Response, Cookie
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Task 5.1 - Cookie Auth")

# Fake user DB
USERS = {
    "user123": {"password": "password123", "name": "John Doe", "email": "user123@example.com"},
    "admin": {"password": "admin123", "name": "Admin User", "email": "admin@example.com"},
}

# Active sessions: token -> username
sessions: dict[str, str] = {}


class LoginRequest(BaseModel):
    username: str
    password: str


@app.post("/login")
def login(body: LoginRequest, response: Response):
    user = USERS.get(body.username)
    if not user or user["password"] != body.password:
        response.status_code = 401
        return {"message": "Invalid credentials"}

    token = str(uuid.uuid4())
    sessions[token] = body.username

    response.set_cookie(
        key="session_token",
        value=token,
        httponly=True,
        max_age=3600,
    )
    return {"message": "Login successful"}


@app.get("/user")
def get_user(response: Response, session_token: Optional[str] = Cookie(default=None)):
    if not session_token or session_token not in sessions:
        response.status_code = 401
        return {"message": "Unauthorized"}

    username = sessions[session_token]
    user = USERS[username]
    return {
        "username": username,
        "name": user["name"],
        "email": user["email"],
    }
