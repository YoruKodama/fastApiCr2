import re
from datetime import datetime
from fastapi import FastAPI, Response
from pydantic import BaseModel, field_validator
from typing import Annotated
from fastapi import Header

app = FastAPI(title="Task 5.5 - CommonHeaders Model")

ACCEPT_LANGUAGE_PATTERN = re.compile(
    r"^[a-zA-Z]{1,8}(-[a-zA-Z0-9]{1,8})?(,[a-zA-Z]{1,8}(-[a-zA-Z0-9]{1,8})?(;q=\d(\.\d)?)?)*$"
)


class CommonHeaders(BaseModel):
    user_agent: str = Header(alias="user-agent")
    accept_language: str = Header(alias="accept-language")

    model_config = {"populate_by_name": True}

    @field_validator("accept_language")
    @classmethod
    def validate_accept_language(cls, v):
        if not ACCEPT_LANGUAGE_PATTERN.match(v):
            raise ValueError("Invalid format for Accept-Language header")
        return v


def extract_headers(
    user_agent: Annotated[str, Header(alias="user-agent")] = ...,
    accept_language: Annotated[str, Header(alias="accept-language")] = ...,
) -> dict:
    if not ACCEPT_LANGUAGE_PATTERN.match(accept_language):
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="Invalid format for Accept-Language header")
    return {"User-Agent": user_agent, "Accept-Language": accept_language}


@app.get("/headers")
def get_headers(
    user_agent: Annotated[str, Header(alias="user-agent")] = ...,
    accept_language: Annotated[str, Header(alias="accept-language")] = ...,
):
    if not ACCEPT_LANGUAGE_PATTERN.match(accept_language):
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="Invalid format for Accept-Language header")
    return {
        "User-Agent": user_agent,
        "Accept-Language": accept_language,
    }


@app.get("/info")
def get_info(
    response: Response,
    user_agent: Annotated[str, Header(alias="user-agent")] = ...,
    accept_language: Annotated[str, Header(alias="accept-language")] = ...,
):
    if not ACCEPT_LANGUAGE_PATTERN.match(accept_language):
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="Invalid format for Accept-Language header")

    server_time = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    response.headers["X-Server-Time"] = server_time

    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": user_agent,
            "Accept-Language": accept_language,
        },
    }
