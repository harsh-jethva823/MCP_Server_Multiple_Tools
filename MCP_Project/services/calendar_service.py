from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any


class CalendarService:
    """A lightweight calendar helper that supports offline-safe scheduling logic."""

    def __init__(self, credentials_path: str | None = None) -> None:
        self.credentials_path = credentials_path

    def create_event(self, title: str, start_time: str, end_time: str, description: str | None = None) -> dict[str, Any]:
        """Validate a basic event payload and return a normalized representation."""
        if not title or not start_time or not end_time:
            raise ValueError("Title, start_time, and end_time are required")

        start_dt = datetime.fromisoformat(start_time)
        end_dt = datetime.fromisoformat(end_time)
        if end_dt <= start_dt:
            raise ValueError("end_time must be after start_time")

        return {
            "title": title.strip(),
            "start_time": start_dt.isoformat(),
            "end_time": end_dt.isoformat(),
            "description": description.strip() if description else "",
        }

    def update_event(self, event_id: str, updates: dict[str, Any]) -> dict[str, Any]:
        """Return an update payload for an event with validated fields."""
        if not event_id:
            raise ValueError("event_id is required")
        if not updates:
            raise ValueError("updates must not be empty")
        return {"event_id": event_id, "updates": updates}

    def list_today_events(self, events: list[dict[str, Any]], reference_time: str | None = None) -> list[dict[str, Any]]:
        """Filter events that occur on the current day."""
        if reference_time is None:
            reference_time = datetime.utcnow().isoformat()
        reference_dt = datetime.fromisoformat(reference_time)
        day_start = reference_dt.replace(hour=0, minute=0, second=0, microsecond=0)
        day_end = day_start + timedelta(days=1)
        return [event for event in events if self._event_occurs_on_day(event, day_start, day_end)]

    def list_weekly_schedule(self, events: list[dict[str, Any]], reference_time: str | None = None) -> list[dict[str, Any]]:
        """Filter events that occur within the next 7 days."""
        if reference_time is None:
            reference_time = datetime.utcnow().isoformat()
        reference_dt = datetime.fromisoformat(reference_time)
        week_start = reference_dt.replace(hour=0, minute=0, second=0, microsecond=0)
        week_end = week_start + timedelta(days=7)
        return [event for event in events if self._event_occurs_on_day(event, week_start, week_end)]

    def detect_conflicts(self, events: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Find overlapping events in a collection."""
        conflicts: list[dict[str, Any]] = []
        for index, event in enumerate(events):
            for other in events[index + 1 :]:
                if self._overlaps(event, other):
                    conflicts.append({"event_a": event, "event_b": other})
        return conflicts

    def suggest_free_slots(self, events: list[dict[str, Any]], day_start: str, day_end: str, duration_minutes: int) -> list[dict[str, Any]]:
        """Suggest free time blocks within a day."""
        if duration_minutes <= 0:
            raise ValueError("duration_minutes must be positive")

        start_dt = datetime.fromisoformat(day_start)
        end_dt = datetime.fromisoformat(day_end)
        if end_dt <= start_dt:
            raise ValueError("day_end must be after day_start")

        slots: list[dict[str, Any]] = []
        current = start_dt
        for event in sorted(events, key=lambda item: item.get("start_time", "")):
            event_start = datetime.fromisoformat(event["start_time"])
            event_end = datetime.fromisoformat(event["end_time"])
            if event_start >= end_dt or event_end <= start_dt:
                continue
            if current + timedelta(minutes=duration_minutes) <= event_start:
                slots.append({"start_time": current.isoformat(), "end_time": event_start.isoformat()})
            current = max(current, event_end)
        if current + timedelta(minutes=duration_minutes) <= end_dt:
            slots.append({"start_time": current.isoformat(), "end_time": end_dt.isoformat()})
        return slots

    def _event_occurs_on_day(self, event: dict[str, Any], day_start: datetime, day_end: datetime) -> bool:
        start_time = datetime.fromisoformat(event["start_time"])
        end_time = datetime.fromisoformat(event["end_time"])
        return start_time < day_end and end_time > day_start

    def _overlaps(self, first: dict[str, Any], second: dict[str, Any]) -> bool:
        first_start = datetime.fromisoformat(first["start_time"])
        first_end = datetime.fromisoformat(first["end_time"])
        second_start = datetime.fromisoformat(second["start_time"])
        second_end = datetime.fromisoformat(second["end_time"])
        return first_start < second_end and second_start < first_end
