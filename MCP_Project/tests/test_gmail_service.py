from __future__ import annotations

from services.gmail_service import GmailService


def test_build_search_query_uses_unread_and_query_terms() -> None:
    service = GmailService(credentials_path=None)
    query = service.build_search_query("invoice", unread_only=True, label="important")

    assert "invoice" in query
    assert "is:unread" in query
    assert "label:important" in query


def test_summarize_messages_creates_a_short_summary() -> None:
    service = GmailService(credentials_path=None)
    messages = [
        {
            "id": "1",
            "subject": "Quarterly planning",
            "snippet": "Please review the Q3 plan before Friday.",
            "from": "ops@example.com",
        }
    ]

    summary = service.summarize_messages(messages)

    assert "Quarterly planning" in summary
    assert "Friday" in summary


def test_detect_important_messages_flags_priority_terms() -> None:
    service = GmailService(credentials_path=None)
    messages = [
        {
            "id": "2",
            "subject": "Urgent: payment confirmation",
            "snippet": "Please confirm the wire transfer today.",
            "from": "finance@example.com",
        }
    ]

    important = service.detect_important_messages(messages)

    assert len(important) == 1
    assert important[0]["id"] == "2"
