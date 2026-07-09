from __future__ import annotations

from typing import Any

from services.sqlite_memory_service import SQLiteMemoryService
from server import mcp

sqlite_memory_service = SQLiteMemoryService()


@mcp.tool()
def sqlite_set_preference(key: str, value: str) -> dict[str, Any]:
    """Store a preference value in the local SQLite database."""
    return sqlite_memory_service.set_preference(key, value)


@mcp.tool()
def sqlite_get_preference(key: str) -> Any | None:
    """Retrieve a stored preference value."""
    return sqlite_memory_service.get_preference(key)


@mcp.tool()
def sqlite_append_session_event(session_id: str, event: str, payload: str | None = None) -> dict[str, Any]:
    """Append a session event to the local SQLite history table."""
    parsed_payload = payload if payload is None else payload
    return sqlite_memory_service.append_session_event(session_id, event, parsed_payload)


@mcp.tool()
def sqlite_get_session_history(session_id: str) -> list[dict[str, Any]]:
    """Retrieve stored events for a session."""
    return sqlite_memory_service.get_session_history(session_id)


@mcp.tool()
def sqlite_log_event(level: str, message: str) -> dict[str, Any]:
    """Record a log entry in the local SQLite database."""
    return sqlite_memory_service.log_event(level, message)


@mcp.tool()
def sqlite_get_recent_logs(limit: int = 10) -> list[dict[str, Any]]:
    """Retrieve recent log entries."""
    return sqlite_memory_service.get_recent_logs(limit)
