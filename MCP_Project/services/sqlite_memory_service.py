from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class SQLiteMemoryService:
    """SQLite-backed storage for preferences, session history, and logs."""

    def __init__(self, db_path: str | None = None) -> None:
        self.db_path = Path(db_path or "./database/app.db")
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize_database()

    def _initialize_database(self) -> None:
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS preferences (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS session_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    event TEXT NOT NULL,
                    payload TEXT,
                    created_at TEXT NOT NULL
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    level TEXT NOT NULL,
                    message TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            connection.commit()

    def set_preference(self, key: str, value: Any) -> dict[str, Any]:
        """Store a preference value as JSON."""
        if not key.strip():
            raise ValueError("key must not be empty")
        payload = json.dumps(value)
        updated_at = self._timestamp()
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO preferences (key, value, updated_at) VALUES (?, ?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value, updated_at=excluded.updated_at",
                (key, payload, updated_at),
            )
            connection.commit()
        return {"key": key, "value": value, "updated_at": updated_at}

    def get_preference(self, key: str) -> Any | None:
        """Retrieve a stored preference value."""
        with sqlite3.connect(self.db_path) as connection:
            row = connection.execute("SELECT value FROM preferences WHERE key = ?", (key,)).fetchone()
        if row is None:
            return None
        return json.loads(row[0])

    def append_session_event(self, session_id: str, event: str, payload: Any | None = None) -> dict[str, Any]:
        """Append an event to the session history table."""
        created_at = self._timestamp()
        serialized_payload = json.dumps(payload) if payload is not None else None
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO session_history (session_id, event, payload, created_at) VALUES (?, ?, ?, ?)",
                (session_id, event, serialized_payload, created_at),
            )
            connection.commit()
        return {"session_id": session_id, "event": event, "payload": payload, "created_at": created_at}

    def get_session_history(self, session_id: str) -> list[dict[str, Any]]:
        """Retrieve stored events for a session."""
        with sqlite3.connect(self.db_path) as connection:
            rows = connection.execute(
                "SELECT session_id, event, payload, created_at FROM session_history WHERE session_id = ? ORDER BY id ASC",
                (session_id,),
            ).fetchall()
        return [
            {
                "session_id": row[0],
                "event": row[1],
                "payload": json.loads(row[2]) if row[2] is not None else None,
                "created_at": row[3],
            }
            for row in rows
        ]

    def log_event(self, level: str, message: str) -> dict[str, Any]:
        """Record an arbitrary log event."""
        created_at = self._timestamp()
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO logs (level, message, created_at) VALUES (?, ?, ?)",
                (level, message, created_at),
            )
            connection.commit()
        return {"level": level, "message": message, "created_at": created_at}

    def get_recent_logs(self, limit: int = 10) -> list[dict[str, Any]]:
        """Retrieve recent log entries."""
        if limit <= 0:
            raise ValueError("limit must be positive")
        with sqlite3.connect(self.db_path) as connection:
            rows = connection.execute(
                "SELECT level, message, created_at FROM logs ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [{"level": row[0], "message": row[1], "created_at": row[2]} for row in rows]

    def _timestamp(self) -> str:
        return datetime.now(timezone.utc).isoformat()
