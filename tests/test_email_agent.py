import sys
from io import StringIO
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.agents.email_agent import EmailInterpreterAgent
from app.models.email_models import EmailMessage, EmailSummary


class FakeGmailService:
    def __init__(self, emails):
        self._emails = emails
        self.last_max_results = None

    def get_latest_emails(self, max_results=3):
        self.last_max_results = max_results
        return self._emails


class FakeOpenAIService:
    def __init__(self, summary):
        self._summary = summary
        self.last_emails = None

    def summarize_emails(self, emails):
        self.last_emails = emails
        return self._summary


def test_agent_orchestrates_services_and_formats_report(capsys):
    emails = [EmailMessage(sender="a@example.com", subject="Test", received_time="2024-01-01")]
    summary = EmailSummary(summary_text="A short summary", action_items=["Reply soon"], urgent=True)

    agent = EmailInterpreterAgent(
        gmail_service=FakeGmailService(emails),
        openai_service=FakeOpenAIService(summary),
    )

    result = agent.run(max_results=2)

    assert result.summary_text == "A short summary"
    assert result.action_items == ["Reply soon"]
    assert result.urgent is True

    report = agent.print_formatted_report(result)
    assert "Summary" in report
    assert "Action Items" in report
    assert "Urgent" in report
