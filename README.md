# email-interpreter-agent

A Python application to summarize Gmail emails using the Gmail API and OpenAI.

## Project structure

- `app/`
  - `agents/` - orchestrates high-level agent flows and task delegation
  - `services/` - contains integration components for external APIs and business operations
  - `models/` - data models, DTOs, and validation schemas
  - `prompts/` - prompt templates and curated instructions for LLM calls
  - `config/` - configuration loading and environment-specific settings
  - `utils/` - reusable helpers and utilities
- `tests/` - unit and integration tests
- `docs/` - project documentation and architecture notes

## Requirements

- Python 3.12+
- Virtual environment
- `requirements.txt`
- `.env.example`

## Setup

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate the virtual environment:

Windows:
```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` and fill in credentials.
