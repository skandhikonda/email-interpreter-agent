from __future__ import annotations

import logging

from dotenv import load_dotenv

from app.services.gmail_service import GmailService
from app.services.openai_service import OpenAIService


def main() -> None:
    load_dotenv()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )

    try:
        gmail_service = GmailService()
        emails = gmail_service.get_latest_emails(max_results=3)

        if not emails:
            logging.info("No recent emails available to summarize.")
            return

        ai_service = OpenAIService()
        summary = ai_service.summarize_emails(emails)

        print("Summary:")
        print(summary.summary_text)
        print()
        print("Action Items:")
        for item in summary.action_items:
            print(f"- {item}")
        print()
        print("Urgent:", "Yes" if summary.urgent else "No")
    except Exception as error:
        logging.exception("Failed to retrieve or summarize Gmail messages.")
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
