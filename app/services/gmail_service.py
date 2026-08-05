"""Gmail API integration service."""

from __future__ import annotations

import logging
import os
from typing import List

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from app.models.email_models import EmailMessage


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")


class GmailService:
    """Handles Gmail API communication and message retrieval."""

    SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
    TOKEN_URI = "https://oauth2.googleapis.com/token"

    def __init__(self, client_id: str | None = None, client_secret: str | None = None, refresh_token: str | None = None) -> None:
        self.client_id = client_id or os.getenv("GMAIL_CLIENT_ID")
        self.client_secret = client_secret or os.getenv("GMAIL_CLIENT_SECRET")
        self.refresh_token = refresh_token or os.getenv("GMAIL_REFRESH_TOKEN")

        self._validate_configuration()
        self.service = self._build_gmail_service()

    def _validate_configuration(self) -> None:
        missing = []

        if not self.client_id:
            missing.append("GMAIL_CLIENT_ID")
        if not self.client_secret:
            missing.append("GMAIL_CLIENT_SECRET")
        if not self.refresh_token:
            missing.append("GMAIL_REFRESH_TOKEN")

        if missing:
            raise ValueError(f"Missing required Gmail configuration: {', '.join(missing)}")

    def _create_credentials(self) -> Credentials:
        credentials = Credentials(
            token=None,
            refresh_token=self.refresh_token,
            token_uri=self.TOKEN_URI,
            client_id=self.client_id,
            client_secret=self.client_secret,
            scopes=self.SCOPES,
        )

        try:
            if not credentials.valid or credentials.expired:
                logger.info("Refreshing Gmail credentials.")
                credentials.refresh(Request())
        except Exception as error:
            logger.exception("Failed to refresh Gmail credentials.")
            raise RuntimeError("Unable to authenticate with Gmail.") from error

        return credentials

    def _build_gmail_service(self):
        try:
            credentials = self._create_credentials()
            return build("gmail", "v1", credentials=credentials)
        except Exception as error:
            logger.exception("Failed to build Gmail API client.")
            raise RuntimeError("Unable to initialize Gmail API client.") from error

    def get_latest_emails(self, max_results: int = 3) -> List[EmailMessage]:
        """Retrieve the latest email metadata from the Gmail inbox."""
        try:
            response = (
                self.service.users()
                .messages()
                .list(
                    userId="me",
                    labelIds=["INBOX"],
                    maxResults=max_results,
                    q="-in:spam -in:trash",
                )
                .execute()
            )
        except HttpError as error:
            logger.exception("Gmail API error while listing messages.")
            raise RuntimeError("Failed to list Gmail messages.") from error

        messages = response.get("messages", []) or []
        emails: List[EmailMessage] = []

        for message in messages:
            message_id = message.get("id")
            if not message_id:
                continue

            try:
                message_data = (
                    self.service.users()
                    .messages()
                    .get(
                        userId="me",
                        id=message_id,
                        format="metadata",
                        metadataHeaders=["From", "Subject", "Date"],
                    )
                    .execute()
                )
            except HttpError as error:
                logger.warning("Failed to fetch message %s: %s", message_id, error)
                continue

            payload = message_data.get("payload", {})
            headers = payload.get("headers", [])
            email = EmailMessage.from_headers(headers)
            emails.append(email)

        return emails

    def print_latest_emails(self, max_results: int = 3) -> None:
        """Print sender, subject, and received time for the latest emails."""
        emails = self.get_latest_emails(max_results=max_results)

        if not emails:
            logger.info("No recent emails found.")
            return

        for index, email in enumerate(emails, start=1):
            print(f"Email {index}:")
            print(f"  Sender: {email.sender}")
            print(f"  Subject: {email.subject}")
            print(f"  Received: {email.received_time}")
            print()
