import json
import random
from pathlib import Path

BASE_DIR = Path("data")
ARTICLES_DIR = BASE_DIR / "articles"
TICKETS_DIR = BASE_DIR / "tickets"

ARTICLES_DIR.mkdir(parents=True, exist_ok=True)
TICKETS_DIR.mkdir(parents=True, exist_ok=True)


ARTICLES = [
    (
        "getting_started.md",
        """
# Getting Started

Welcome to CloudFlow.

Create your first workflow:

1. Login
2. Create Project
3. Add Trigger
4. Add Actions
5. Save Workflow

Version: 2.4
"""
    ),
    (
        "export_data.md",
        """
# Export Data

CloudFlow allows users to export workflow data.

1. Login
2. Navigate to Settings
3. Click Data Export
4. Select CSV or JSON
5. Click Generate Export

Exports remain available for 24 hours.
"""
    ),
    (
        "api_keys.md",
        """
# API Keys

Generate API keys from:

Settings > Developer > API Keys

- Rotate keys every 90 days
- Maximum 5 active keys
"""
    ),
    (
        "billing.md",
        """
# Billing

Manage subscriptions from:

Settings > Billing

Plans:
- Starter
- Professional
- Enterprise
"""
    ),
    (
        "password_reset.md",
        """
# Reset Password

1. Click Forgot Password
2. Enter email
3. Open reset link
4. Set new password

Links expire after 30 minutes.
"""
    ),
    (
        "integrations.md",
        """
# Integrations

Supported integrations:

- Slack
- Jira
- GitHub
- Salesforce
"""
    ),
    (
        "webhooks.md",
        """
# Webhooks

Supported events:

- Workflow Completed
- Workflow Failed
- User Created

Retries: 3 attempts
"""
    ),
    (
        "rate_limits.md",
        """
# API Rate Limits

Starter: 1000 requests/hour

Enterprise: 10000 requests/hour

Error:
429 TOO_MANY_REQUESTS
"""
    ),
    (
        "user_management.md",
        """
# User Management

Roles:

- Admin
- Editor
- Viewer

Admins can invite or remove users.
"""
    ),
    (
        "troubleshooting_login.md",
        """
# Login Troubleshooting

Common causes:

- Wrong password
- Expired password
- Browser cache issue

Clear cache and retry.
"""
    )
]


def generate_articles():
    for filename, content in ARTICLES:
        with open(ARTICLES_DIR / filename, "w", encoding="utf-8") as f:
            f.write(content.strip())


def generate_tickets():
    ticket_templates = [
        {
            "question": "How do I export my data?",
            "intent": "how_to",
            "resolution": "Navigate to Settings > Data Export."
        },
        {
            "question": "Where can I generate API keys?",
            "intent": "account",
            "resolution": "Settings > Developer > API Keys."
        },
        {
            "question": "How do I reset my password?",
            "intent": "account",
            "resolution": "Use Forgot Password on login screen."
        },
        {
            "question": "Why am I getting error 429?",
            "intent": "bug",
            "resolution": "Rate limit exceeded."
        },
        {
            "question": "How do I download invoices?",
            "intent": "billing",
            "resolution": "Go to Billing section."
        }
    ]

    tickets = []

    for i in range(1, 26):
        sample = random.choice(ticket_templates)

        tickets.append(
            {
                "id": f"TKT{i:03}",
                "customer_question": sample["question"],
                "intent": sample["intent"],
                "resolution": sample["resolution"],
                "tags": [sample["intent"]],
                "resolved_at": f"2025-{random.randint(1,12):02}-15"
            }
        )

    with open(
        TICKETS_DIR / "resolved_tickets.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(tickets, f, indent=2)


if __name__ == "__main__":
    generate_articles()
    generate_tickets()

    print("Knowledge base generated successfully.")