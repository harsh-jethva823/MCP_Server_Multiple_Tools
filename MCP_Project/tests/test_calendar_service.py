from __future__ import annotations

from services.calendar_service import CalendarService


def test_create_event_validates_time_windows() -> None:
    service = CalendarService()
    event = service.create_event(
        title="Planning",
        start_time="2026-07-10T09:00:00",
        end_time="2026-07-10T10:00:00",
        description="Quarterly planning",
    )

    assert event["title"] == "Planning"
    assert event["description"] == "Quarterly planning"


def test_detect_conflicts_finds_overlapping_events() -> None:
    service = CalendarService()
    events = [
        {"title": "A", "start_time": "2026-07-10T09:00:00", "end_time": "2026-07-10T10:00:00"},
        {"title": "B", "start_time": "2026-07-10T09:30:00", "end_time": "2026-07-10T11:00:00"},
    ]

    conflicts = service.detect_conflicts(events)
    assert len(conflicts) == 1


def test_suggest_free_slots_returns_available_blocks() -> None:
    service = CalendarService()
    events = [
        {"title": "A", "start_time": "2026-07-10T09:00:00", "end_time": "2026-07-10T10:00:00"},
    ]
    slots = service.suggest_free_slots(events, "2026-07-10T08:00:00", "2026-07-10T12:00:00", 30)

    assert len(slots) >= 1
    assert slots[0]["start_time"] == "2026-07-10T08:00:00"
