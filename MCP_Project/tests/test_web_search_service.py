from __future__ import annotations

from services.web_search_service import WebSearchService


def test_web_search_summary_and_comparison() -> None:
    service = WebSearchService(provider="duckduckgo")
    results = [
        {"title": "Example One", "source": "Example", "snippet": "First result"},
        {"title": "Example Two", "source": "Example", "snippet": "Second result"},
    ]

    summary = service.summarize_results(results)
    assert "Example One" in summary

    comparison = service.compare_sources(results)
    assert len(comparison) == 2
    assert comparison[0]["source"] == "Example"
