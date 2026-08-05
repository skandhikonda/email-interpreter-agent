from __future__ import annotations

import logging
from html import escape

from dotenv import load_dotenv
from fastapi import FastAPI, Query
from fastapi.responses import HTMLResponse

from app.services.gmail_service import GmailService
from app.services.openai_service import OpenAIService

load_dotenv()

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")

app = FastAPI(title="Email Interpreter Agent")


def _render_page(content: str = "", count: int | None = None) -> str:
    selected_value = count if count is not None else 3
    return f"""
    <html>
        <head>
            <title>Email Interpreter Agent</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                .container {{ max-width: 720px; margin: auto; }}
                label, input, button {{ font-size: 1rem; }}
                .result {{ margin-top: 24px; padding: 18px; border: 1px solid #ccc; border-radius: 8px; background: #f9f9f9; }}
                .error {{ color: #b00020; }}
                .section-title {{ margin-top: 24px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Email Interpreter Agent</h1>
                <p>Enter the number of latest emails to fetch and summarize.</p>
                <form action="/" method="get">
                    <label for="count">Number of emails:</label>
                    <input id="count" name="count" type="number" min="1" max="20" value="{escape(str(selected_value))}" required>
                    <button type="submit">Summarize</button>
                </form>
                {content}
            </div>
        </body>
    </html>
    """


def _render_summary(summary: str, action_items: list[str], urgent: bool) -> str:
    action_list = "".join(f"<li>{escape(item)}</li>" for item in action_items)
    urgent_text = "Yes" if urgent else "No"
    return f"""
    <div class='result'>
        <h2 class='section-title'>Summary</h2>
        <p>{escape(summary)}</p>
        <h3>Action Items</h3>
        <ul>
            {action_list}
        </ul>
        <h3>Urgent</h3>
        <p>{urgent_text}</p>
    </div>
    """


def _render_error(message: str) -> str:
    return f"""
    <div class='result error'>
        <h2 class='section-title'>Error</h2>
        <p>{escape(message)}</p>
    </div>
    """


@app.get("/", response_class=HTMLResponse)
def home(count: int | None = Query(None, ge=1, le=20)) -> HTMLResponse:
    if count is None:
        return HTMLResponse(content=_render_page(), status_code=200)

    try:
        gmail_service = GmailService()
        emails = gmail_service.get_latest_emails(max_results=count)

        if not emails:
            return HTMLResponse(content=_render_page(_render_error("No emails were found in the inbox."), count), status_code=200)

        openai_service = OpenAIService()
        summary = openai_service.summarize_emails(emails)

        content = _render_summary(summary.summary_text, summary.action_items, summary.urgent)
        return HTMLResponse(content=_render_page(content, count), status_code=200)
    except Exception as error:
        logger.exception("Failed to summarize emails via browser request.")
        return HTMLResponse(content=_render_page(_render_error(str(error)), count), status_code=500)
