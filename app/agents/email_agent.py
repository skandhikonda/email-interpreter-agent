"""Coordinator for the email interpreter workflow."""

from __future__ import annotations

from typing import Any

try:
    from app.models.email_models import EmailSummary
except ModuleNotFoundError:
    from models.email_models import EmailSummary


class EmailInterpreterAgent:
    """Orchestrates Gmail retrieval and OpenAI summarization without containing service implementation details."""

    def __init__(self, gmail_service: Any | None = None, openai_service: Any | None = None) -> None:
        self.gmail_service = gmail_service
        self.openai_service = openai_service

    def run(self, max_results: int = 3) -> EmailSummary:
        """Fetch recent emails, summarize them, and return the structured result."""
        if self.gmail_service is None:
            from app.services.gmail_service import GmailService

            self.gmail_service = GmailService()

        if self.openai_service is None:
            from app.services.openai_service import OpenAIService

            self.openai_service = OpenAIService()

        emails = self.gmail_service.get_latest_emails(max_results=max_results)
        if not emails:
            raise ValueError("No emails were found in the inbox.")

        return self.openai_service.summarize_emails(emails)

    def print_formatted_report(self, summary: EmailSummary) -> str:
        """Format a human-readable summary report."""
        action_items = "\n".join(f"- {item}" for item in summary.action_items) or "- None"
        urgent_text = "Yes" if summary.urgent else "No"
        return (
            "Summary\n"
            "-------\n"
            f"{summary.summary_text}\n\n"
            "Action Items\n"
            "------------\n"
            f"{action_items}\n\n"
            f"Urgent: {urgent_text}"
        )
