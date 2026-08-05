"""OpenAI integration service for email interpretation."""

from __future__ import annotations

import json
import logging
import os
from typing import Any

from openai import OpenAI,OpenAIError
from app.models.email_models import EmailMessage, EmailSummary

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")


class OpenAIService:
    """Handles OpenAI API calls for email summarization and analysis."""

    DEFAULT_MODEL = "gpt-4o-mini"

    def __init__(
        self,
        client: OpenAI | None = None,
        api_key: str | None = None,
        model_name: str | None = None,
    ) -> None:
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model_name = model_name or os.getenv("OPENAI_MODEL", self.DEFAULT_MODEL)
        self.client = client or self._create_client()
        self._validate_configuration()

    def _validate_configuration(self) -> None:
        """Validate that required OpenAI configuration is present."""
        missing = []
        if not self.api_key:
            missing.append("OPENAI_API_KEY")
        if not self.model_name:
            missing.append("OPENAI_MODEL")

        if missing:
            raise ValueError(f"Missing required OpenAI configuration: {', '.join(missing)}")

    def _create_client(self) -> OpenAI:
        """Create the OpenAI client using the configured API key."""
        try:
            return OpenAI(api_key=self.api_key)
        except Exception as error:
            logger.exception("Failed to instantiate OpenAI client.")
            raise RuntimeError("Unable to initialize OpenAI client.") from error

    def summarize_emails(self, emails: list[EmailMessage]) -> EmailSummary:
        """Summarize a list of emails and return structured summary data."""
        if not emails:
            raise ValueError("No emails provided for summarization.")

        logger.info("Starting email summarization request.")
        logger.info("Processing %d emails.", len(emails))

        prompt = self._build_prompt(emails)

        try:
            response = self.client.responses.create(
                model=self.model_name,
                input=prompt,
            )
            logger.info("OpenAI summarization request completed successfully.")
        except OpenAIError as error:
            logger.exception("OpenAI API error during summarization.")
            raise RuntimeError("OpenAI API request failed.") from error
        except Exception as error:
            logger.exception("Unexpected error during OpenAI summarization.")
            raise RuntimeError("OpenAI summarization failed.") from error

        return self._parse_response(response)

    def _build_prompt(self, emails: list[EmailMessage]) -> str:
        """Construct the prompt that will be sent to the OpenAI model."""
        email_text = []
        for index, email in enumerate(emails, start=1):
            email_text.append(
                f"Email {index}:\n"
                f"Sender: {email.sender}\n"
                f"Subject: {email.subject}\n"
                f"Received: {email.received_time}\n"
            )

        instructions = (
            "You are an expert email assistant. "
            "Summarize the following emails, extract action items, and identify whether any message is urgent. "
            "Respond only in valid JSON with the keys summary_text, action_items, and urgent. "
            "The action_items value should be a list of strings. "
            "The urgent value should be true if any email is urgent, otherwise false."
        )

        prompt = (
            f"{instructions}\n\n"
            "Emails:\n"
            + "\n".join(email_text)
            + "\n\nRespond with JSON only."
        )

        return prompt

    def _parse_response(self, response: Any) -> EmailSummary:
        """Parse the OpenAI response into an EmailSummary object."""
        content = self._extract_response_text(response)
        logger.info("Response text: %r", content)

        content = content.strip()

        if content.startswith("```"):
            lines = content.splitlines()

        # Remove opening fence (``` or ```json)
        lines = lines[1:]

        # Remove closing fence if present
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        content = "\n".join(lines)
        logger.info("Response text: %r", content)

        try:
            parsed = json.loads(content)
        except json.JSONDecodeError as error:
            logger.exception("Failed to parse OpenAI response as JSON.")
            raise RuntimeError("OpenAI response could not be parsed as JSON.") from error

        summary_text = parsed.get("summary_text", "")
        action_items = parsed.get("action_items", [])
        urgent = parsed.get("urgent", False)

        if not isinstance(action_items, list):
            raise RuntimeError("OpenAI response contained an invalid action_items format.")

        return EmailSummary(
            summary_text=str(summary_text),
            action_items=[str(item) for item in action_items],
            urgent=bool(urgent),
        )

    def _extract_response_text(self, response: Any) -> str:
        """Extract text output from the OpenAI response object."""
        output_text = getattr(response, "output_text", None)
        if output_text:
            return str(output_text).strip()

        output_parts: list[str] = []
        for item in getattr(response, "output", []) or []:
            if item is None:
                continue

            if hasattr(item, "content"):
                for chunk in getattr(item, "content", []) or []:
                    if chunk is None:
                        continue
                    if isinstance(chunk, str):
                        output_parts.append(chunk)
                    elif hasattr(chunk, "text"):
                        output_parts.append(str(getattr(chunk, "text")))
                    elif isinstance(chunk, dict):
                        output_parts.append(str(chunk.get("text", "")))
            elif isinstance(item, dict):
                for chunk in item.get("content", []) or []:
                    if isinstance(chunk, dict):
                        output_parts.append(str(chunk.get("text", "")))
                    elif isinstance(chunk, str):
                        output_parts.append(chunk)
            elif hasattr(item, "text"):
                output_parts.append(str(getattr(item, "text")))

        extracted = "".join(output_parts).strip()
        if extracted:
            return extracted

        if hasattr(response, "to_json"):
            try:
                return response.to_json()
            except Exception:
                pass

        return ""
