from __future__ import annotations

from typing import Any

from services.gmail_service import GmailService
from server import mcp

gmail_service = GmailService()


@mcp.tool()
def gmail_read_inbox(query: str | None = None, unread_only: bool = False, max_results: int = 5) -> dict[str, Any]:
    """Return a lightweight inbox representation for Gmail-style messages."""
    return {
        "query": query or "in:inbox",
        "unread_only": unread_only,
        "max_results": max_results,
        "messages": [],
        "note": "This scaffold uses a local-safe representation until Gmail API credentials are configured.",
    }


@mcp.tool()
def gmail_search_emails(query: str, unread_only: bool = False, label: str | None = None, max_results: int = 10) -> dict[str, Any]:
    """Build and return a Gmail search query and a local-safe result payload."""
    built_query = gmail_service.build_search_query(query=query, unread_only=unread_only, label=label, max_results=max_results)
    return {
        "query": built_query,
        "messages": [],
        "note": "Search results are prepared locally until Gmail API credentials are available.",
    }


@mcp.tool()
def gmail_read_unread_emails(max_results: int = 5) -> dict[str, Any]:
    """Build a payload representing unread messages in the inbox."""
    return {
        "max_results": max_results,
        "messages": [],
        "note": "Unread mailbox access requires Gmail API authorization.",
    }


@mcp.tool()
def gmail_draft_email(to: str, subject: str, body: str) -> dict[str, str]:
    """Validate and return a formatted draft email payload."""
    return gmail_service.format_draft_message(to=to, subject=subject, body=body)


@mcp.tool()
def gmail_summarize_messages(messages: list[dict[str, Any]]) -> str:
    """Summarize a list of Gmail-like messages."""
    return gmail_service.summarize_messages(messages)


@mcp.tool()
def gmail_detect_important_emails(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return messages that appear important based on heuristic rules."""
    return gmail_service.detect_important_messages(messages)
