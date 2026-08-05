"""Data models for email objects and summaries."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from email.utils import parsedate_to_datetime
from typing import Any


@dataclass
class EmailMessage:
    """Represents an email message retrieved from Gmail."""

    sender: str
    subject: str
    received_time: str

    @classmethod
    def from_headers(cls, headers: list[dict[str, Any]]) -> "EmailMessage":
        header_map = {header.get("name", ""): header.get("value", "") for header in headers}
        sender = header_map.get("From", "Unknown sender")
        subject = header_map.get("Subject", "(No subject)")
        date_value = header_map.get("Date", "Unknown date")

        try:
            parsed_date = parsedate_to_datetime(date_value)
            received_time = parsed_date.isoformat(sep=" ", timespec="seconds")
        except (TypeError, ValueError, IndexError):
            received_time = date_value

        return cls(sender=sender, subject=subject, received_time=received_time)


@dataclass
class EmailSummary:
    """Represents a summarized email."""

    summary_text: str
    action_items: list[str]
    urgent: bool
