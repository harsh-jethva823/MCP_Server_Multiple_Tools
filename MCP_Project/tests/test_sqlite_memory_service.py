from __future__ import annotations

from pathlib import Path

from services.sqlite_memory_service import SQLiteMemoryService


def test_sqlite_memory_round_trip(tmp_path: Path) -> None:
    db_path = tmp_path / "memory.db"
    service = SQLiteMemoryService(str(db_path))

    service.set_preference("theme", "dark")
    assert service.get_preference("theme") == "dark"

    service.append_session_event("session-1", "started", {"mode": "test"})
    history = service.get_session_history("session-1")
    assert len(history) == 1
    assert history[0]["event"] == "started"

    service.log_event("INFO", "ready")
    logs = service.get_recent_logs(limit=5)
    assert any(entry["message"] == "ready" for entry in logs)
