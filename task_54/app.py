import re
from fastapi import FastAPI, Request, HTTPException

app = FastAPI(title="Task 5.4 - Request Headers")

ACCEPT_LANGUAGE_PATTERN = re.compile(
    r"^[a-zA-Z]{1,8}(-[a-zA-Z0-9]{1,8})?(,[a-zA-Z]{1,8}(-[a-zA-Z0-9]{1,8})?(;q=\d(\.\d)?)?)*$"
)


@app.get("/headers")
def get_headers(request: Request):
    user_agent = request.headers.get("user-agent")
    accept_language = request.headers.get("accept-language")

    if not user_agent:
        raise HTTPException(status_code=400, detail="Missing required header: User-Agent")
    if not accept_language:
        raise HTTPException(status_code=400, detail="Missing required header: Accept-Language")

    # Optional format validation
    if not ACCEPT_LANGUAGE_PATTERN.match(accept_language):
        raise HTTPException(status_code=400, detail="Invalid format for Accept-Language header")

    return {
        "User-Agent": user_agent,
        "Accept-Language": accept_language,
    }
