from __future__ import annotations

from typing import Any

from services.calendar_service import CalendarService
from server import mcp

calendar_service = CalendarService()


@mcp.tool()
def calendar_create_event(title: str, start_time: str, end_time: str, description: str | None = None) -> dict[str, Any]:
    """Create and validate a calendar event payload."""
    return calendar_service.create_event(title=title, start_time=start_time, end_time=end_time, description=description)


@mcp.tool()
def calendar_update_event(event_id: str, updates: dict[str, Any]) -> dict[str, Any]:
    """Return a normalized update request for an existing event."""
    return calendar_service.update_event(event_id=event_id, updates=updates)


@mcp.tool()
def calendar_delete_event(event_id: str) -> dict[str, str]:
    """Return a deletion request payload for a calendar event."""
    if not event_id:
        raise ValueError("event_id is required")
    return {"event_id": event_id, "status": "scheduled_for_deletion"}


@mcp.tool()
def calendar_list_today_events(events: list[dict[str, Any]], reference_time: str | None = None) -> list[dict[str, Any]]:
    """Return events scheduled for the current day."""
    return calendar_service.list_today_events(events=events, reference_time=reference_time)


@mcp.tool()
def calendar_list_weekly_schedule(events: list[dict[str, Any]], reference_time: str | None = None) -> list[dict[str, Any]]:
    """Return events scheduled for the next 7 days."""
    return calendar_service.list_weekly_schedule(events=events, reference_time=reference_time)


@mcp.tool()
def calendar_detect_conflicts(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Find overlapping events in a collection."""
    return calendar_service.detect_conflicts(events=events)


@mcp.tool()
def calendar_suggest_free_slots(events: list[dict[str, Any]], day_start: str, day_end: str, duration_minutes: int) -> list[dict[str, Any]]:
    """Suggest free meeting slots for the provided day based on existing events."""
    return calendar_service.suggest_free_slots(
        events=events,
        day_start=day_start,
        day_end=day_end,
        duration_minutes=duration_minutes,
    )
