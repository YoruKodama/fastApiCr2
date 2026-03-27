import uuid
from fastapi import FastAPI, Response, Cookie
from pydantic import BaseModel
from typing import Optional
from itsdangerous import URLSafeSerializer, BadSignature

app = FastAPI(title="Task 5.2 - Signed Cookie Auth")

SECRET_KEY = "super-secret-key-change-in-production"
serializer = URLSafeSerializer(SECRET_KEY)

USERS = {
    "user123": {"password": "password123", "name": "John Doe", "email": "user123@example.com"},
    "admin": {"password": "admin123", "name": "Admin User", "email": "admin@example.com"},
}

# user_id (UUID) -> username
user_store: dict[str, str] = {}


class LoginRequest(BaseModel):
    username: str
    password: str


@app.post("/login")
def login(body: LoginRequest, response: Response):
    user = USERS.get(body.username)
    if not user or user["password"] != body.password:
        response.status_code = 401
        return {"message": "Invalid credentials"}

    user_id = str(uuid.uuid4())
    user_store[user_id] = body.username

    # Sign the user_id — itsdangerous produces <user_id>.<signature> internally
    signed_token = serializer.dumps(user_id)

    response.set_cookie(
        key="session_token",
        value=signed_token,
        httponly=True,
        max_age=3600,
    )
    return {"message": "Login successful", "user_id": user_id}


@app.get("/profile")
def get_profile(response: Response, session_token: Optional[str] = Cookie(default=None)):
    if not session_token:
        response.status_code = 401
        return {"message": "Unauthorized"}

    try:
        user_id = serializer.loads(session_token)
    except BadSignature:
        response.status_code = 401
        return {"message": "Unauthorized"}

    username = user_store.get(user_id)
    if not username:
        response.status_code = 401
        return {"message": "Unauthorized"}

    user = USERS[username]
    return {
        "user_id": user_id,
        "username": username,
        "name": user["name"],
        "email": user["email"],
    }
