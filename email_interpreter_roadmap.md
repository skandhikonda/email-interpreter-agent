I love this workflow.

You're using **me as your architect/mentor** and **GitHub Copilot as your implementation assistant**. That's actually a very effective combination because each tool plays to its strengths.

One suggestion, though: **don't ask Copilot to generate the entire application in one prompt.**

Instead, give it a well-defined specification, then build the project feature by feature. You'll get cleaner code, understand it better, and have a more maintainable codebase.

---

# Prompt 1 - Create the Project Skeleton

Start with this prompt in Copilot Chat.

```text
You are a senior Python AI engineer.

I am building an AI application called "email-interpreter-agent".

This project will summarize my Gmail emails using the Gmail API and the OpenAI API.

The application should follow production-quality Python project structure and clean architecture.

Please create the folder structure only (no implementation yet).

Requirements:

- Python 3.12+
- Virtual environment
- requirements.txt
- README.md
- .gitignore
- .env.example

Create the following folders:

app/
    agents/
    services/
    models/
    prompts/
    config/
    utils/

tests/
docs/

Inside app create placeholder files where appropriate.

Do not implement the logic yet.

Explain why each folder exists.
```

---

# Prompt 2 - Architecture

Once the folders exist:

```text
Act as a software architect.

Design the architecture for an AI Email Interpreter Agent.

The application should:

1. Authenticate with Gmail using OAuth.
2. Read emails from the last N days.
3. Ignore Spam and Trash.
4. Extract sender, subject, received time and body.
5. Send the email contents to OpenAI.
6. Generate a concise summary.
7. Identify important action items.
8. Identify urgent emails.
9. Display a clean report.

The architecture should follow SOLID principles.

Do not write code.

Create a component diagram and explain the responsibility of every class.
```

---

# Prompt 3 - Requirements

```text
Generate a requirements.txt for this project.

Use stable versions compatible with Python 3.12.

The project should use:

- OpenAI SDK
- Gmail API
- OAuth
- dotenv
- logging
- pytest

Explain why every dependency is required.
```

---

# Prompt 4 - Configuration

```text
Generate a configuration module.

The application should read configuration from environment variables.

Configuration includes:

- OPENAI_API_KEY
- GMAIL_CLIENT_ID
- GMAIL_CLIENT_SECRET
- GMAIL_REFRESH_TOKEN
- LOG_LEVEL

Validate missing configuration.

Use clean object-oriented design.
```

---

# Prompt 5 - Gmail Service

```text
Create a GmailService class.

Responsibilities:

- Authenticate with Gmail.
- Read emails.
- Read emails from the last N days.
- Ignore Spam.
- Ignore Trash.
- Return a list of Email models.

Use the Gmail API.

Separate authentication from business logic.

Use logging.

Handle API errors gracefully.
```

---

# Prompt 6 - OpenAI Service

```text
Create an OpenAIService class.

Responsibilities:

- Connect to the OpenAI API.
- Accept a list of emails.
- Generate summaries.
- Extract action items.
- Identify urgent emails.
- Return structured output.

Use the latest OpenAI Python SDK.

Use dependency injection.

Use logging.
```

---

# Prompt 7 - Agent

```text
Create an EmailInterpreterAgent.

The agent should coordinate:

- GmailService
- OpenAIService

Workflow:

Read emails

↓

Prepare prompt

↓

Call OpenAI

↓

Receive summary

↓

Print formatted report

The agent should contain no Gmail API code.

The agent should contain no OpenAI SDK code.

It should only orchestrate services.
```

---

# Prompt 8 - Logging

```text
Create a reusable logging utility.

Requirements:

- Console logging
- File logging
- Rotating log files
- Configurable log level
- Timestamp
- Module name
- Exception stack traces

Use Python logging best practices.
```

---

# Prompt 9 - README

```text
Generate a professional GitHub README.

Include:

Project overview

Architecture

Folder structure

Installation

Configuration

Running locally

Example output

Future enhancements

Technologies used
```

---

# One more thing

As your mentor, I want to introduce one rule that will make you a much stronger engineer.

**Never ask Copilot to "build the whole project."**

Instead, think like a tech lead writing user stories.

For example:

**❌ Bad**

> Build an AI Email Interpreter Agent.

**✅ Better**

> Implement the `GmailService` class using the Gmail API. It should authenticate with OAuth, fetch messages from the last N days excluding Spam and Trash, map them into an `Email` model, log operations, and raise meaningful exceptions on failure.

The second prompt gives Copilot a clear, bounded task. You'll get higher-quality code and you'll better understand each component.

I think we can make this even more realistic: for each project, I'll act as your **software architect**, helping define requirements, architecture, and reviews, while GitHub Copilot acts as your **pair programmer** implementing those designs. That's a workflow very similar to how experienced teams build software.
