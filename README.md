# Email Interpreter Agent

A Python-based agent application that reads recent emails from Gmail, sends them to an OpenAI model for analysis, and produces a structured report highlighting the main summary, action items, and whether any message appears urgent.

## Project Overview

Email Interpreter Agent is designed as a lightweight AI workflow that demonstrates clean separation of concerns:

- the FastAPI layer handles incoming requests
- the agent orchestrates the business flow
- the Gmail service retrieves mailbox data
- the OpenAI service summarizes and structures the information

This project is useful for learning how to build an agent-style application that combines external APIs with LLM-powered reasoning.

## Architecture

The application follows a simple layered architecture:

1. FastAPI app layer
   - serves the web UI and receives requests
2. Agent layer
   - coordinates the workflow between services
3. Service layer
   - GmailService handles Gmail API access
   - OpenAIService handles prompt creation and model interaction
4. Model layer
   - defines structured email and summary objects

This design keeps the agent focused on orchestration rather than embedding Gmail API or OpenAI SDK code directly.

## Folder Structure

```text
email-interpreter-agent/
├── app/
│   ├── agents/
│   ├── services/
│   ├── models/
│   ├── prompts/
│   ├── config/
│   └── utils/
├── tests/
├── docs/
├── main.py
├── requirements.txt
└── README.md
```

## Installation

### Prerequisites

- Python 3.10+
- A virtual environment
- Access to Gmail API credentials
- An OpenAI API key

### Setup steps

```bash
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root with the following values:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini
GMAIL_CLIENT_ID=your_gmail_client_id
GMAIL_CLIENT_SECRET=your_gmail_client_secret
GMAIL_REFRESH_TOKEN=your_gmail_refresh_token
```

Make sure the Gmail credentials are valid for the Gmail API scope `https://www.googleapis.com/auth/gmail.readonly`.

## Running Locally

### CLI mode

Run the console version:

```bash
python main.py

To start the FastAPI app
.\.venv\Scripts\uvicorn.exe app.api:app --reload
```

This prints a formatted report for the latest emails.

### Web mode

Start the FastAPI application:

```bash
uvicorn app.api:app --reload
```

Then open:

```text
http://127.0.0.1:8000/
Modify the C:\Windows\System32\drivers\etc\hosts file to add the user defined api endpoint.
http://myemailbot.local:8000
```

## Example Output

```text
Summary
-------
You have two important emails today: one about a project deadline and one about a customer escalation.

Action Items
------------
- Review the deadline update
- Follow up with the customer

Urgent: Yes
```

## Future Enhancements

Possible improvements for the project include:

- support for reading emails from the last N days instead of the latest inbox batch
- richer prompt engineering and summarization quality checks
- persistent storage for summaries and history
- better retry and error handling for API failures
- authentication improvements and secure secret handling
- Docker support for easier deployment

## Technologies Used

- Python
- FastAPI
- OpenAI SDK
- Google Gmail API
- Pydantic
- Python-dotenv
- pytest

## Testing

Run the test suite with:

```bash
pytest
```
