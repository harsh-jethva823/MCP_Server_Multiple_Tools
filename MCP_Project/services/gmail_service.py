from __future__ import annotations

import os
import re
from typing import Any


class GmailService:
    """A lightweight Gmail helper that supports offline-safe operations."""

    def __init__(self, credentials_path: str | None = None) -> None:
        self.credentials_path = credentials_path or os.getenv("GMAIL_CREDENTIALS_FILE")

    def build_search_query(
        self,
        query: str | None = None,
        unread_only: bool = False,
        label: str | None = None,
        max_results: int = 10,
    ) -> str:
        """Build a Gmail search query string."""
        terms: list[str] = []
        if query:
            terms.append(query.strip())
        if unread_only:
            terms.append("is:unread")
        if label:
            terms.append(f"label:{label}")
        if not terms:
            terms.append("in:inbox")
        return " ".join(terms) + f" {max_results}" if max_results else " ".join(terms)

    def summarize_messages(self, messages: list[dict[str, Any]]) -> str:
        """Create a short summary from a list of Gmail-like message dictionaries."""
        if not messages:
            return "No messages to summarize."

        summaries: list[str] = []
        for message in messages[:5]:
            subject = message.get("subject") or "No subject"
            snippet = message.get("snippet") or ""
            sender = message.get("from") or "unknown sender"
            summaries.append(f"- {subject} from {sender}: {snippet}")
        return "\n".join(summaries)

    def detect_important_messages(self, messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Flag messages that look important based on simple heuristics."""
        important: list[dict[str, Any]] = []
        urgent_terms = ["urgent", "asap", "payment", "invoice", "deadline", "confirm", "important"]
        pattern = re.compile(r"|".join(urgent_terms), re.IGNORECASE)

        for message in messages:
            subject = str(message.get("subject") or "")
            snippet = str(message.get("snippet") or "")
            combined = f"{subject} {snippet}"
            if pattern.search(combined):
                important.append(message)

        return important

    def format_draft_message(self, to: str, subject: str, body: str) -> dict[str, str]:
        """Validate and format a draft message payload."""
        if not to or not subject or not body:
            raise ValueError("To, subject, and body are required")
        return {"to": to.strip(), "subject": subject.strip(), "body": body.strip()}
