import uuid
import time
from fastapi import FastAPI, Response, Cookie
from pydantic import BaseModel
from typing import Optional
from itsdangerous import URLSafeSerializer, BadSignature

app = FastAPI(title="Task 5.3 - Dynamic Session Lifetime")

SECRET_KEY = "super-secret-key-change-in-production"
serializer = URLSafeSerializer(SECRET_KEY)

SESSION_LIFETIME = 300        # 5 minutes in seconds
RENEW_THRESHOLD = 180         # 3 minutes in seconds

USERS = {
    "user123": {"password": "password123", "name": "John Doe", "email": "user123@example.com"},
    "admin": {"password": "admin123", "name": "Admin User", "email": "admin@example.com"},
}

# user_id -> username
user_store: dict[str, str] = {}


def make_token(user_id: str, timestamp: int) -> str:
    """Sign user_id + timestamp together."""
    payload = f"{user_id}.{timestamp}"
    return serializer.dumps(payload)


def parse_token(token: str):
    """Return (user_id, timestamp) or raise BadSignature."""
    payload = serializer.loads(token)   # raises BadSignature if tampered
    parts = payload.split(".", 1)
    if len(parts) != 2:
        raise BadSignature("bad payload")
    user_id, ts_str = parts
    return user_id, int(ts_str)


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
    now = int(time.time())

    token = make_token(user_id, now)
    response.set_cookie(
        key="session_token",
        value=token,
        httponly=True,
        secure=False,
        max_age=SESSION_LIFETIME,
    )
    return {"message": "Login successful", "user_id": user_id}


@app.get("/profile")
def get_profile(response: Response, session_token: Optional[str] = Cookie(default=None)):
    if not session_token:
        response.status_code = 401
        return {"message": "Unauthorized"}

    try:
        user_id, last_active = parse_token(session_token)
    except (BadSignature, ValueError):
        response.status_code = 401
        return {"message": "Invalid session"}

    username = user_store.get(user_id)
    if not username:
        response.status_code = 401
        return {"message": "Unauthorized"}

    now = int(time.time())
    elapsed = now - last_active

    if elapsed >= SESSION_LIFETIME:
        response.status_code = 401
        return {"message": "Session expired"}

    # Renew cookie if 3 min <= elapsed < 5 min
    if elapsed >= RENEW_THRESHOLD:
        new_token = make_token(user_id, now)
        response.set_cookie(
            key="session_token",
            value=new_token,
            httponly=True,
            secure=False,
            max_age=SESSION_LIFETIME,
        )

    user = USERS[username]
    return {
        "user_id": user_id,
        "username": username,
        "name": user["name"],
        "email": user["email"],
        "last_active": last_active,
        "elapsed_seconds": elapsed,
    }
