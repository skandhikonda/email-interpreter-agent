from __future__ import annotations

import logging

from dotenv import load_dotenv

from app.agents.email_agent import EmailInterpreterAgent


def main() -> None:
    load_dotenv()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )

    try:
        agent = EmailInterpreterAgent()
        summary = agent.run(max_results=3)

        print(agent.print_formatted_report(summary))
    except Exception as error:
        logging.exception("Failed to retrieve or summarize Gmail messages.")
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
