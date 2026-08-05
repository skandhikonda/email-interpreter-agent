from __future__ import annotations

from dotenv import load_dotenv

load_dotenv()

from app.api import app  # noqa: E402, F401

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.api:app", host="127.0.0.1", port=8000, reload=True)
