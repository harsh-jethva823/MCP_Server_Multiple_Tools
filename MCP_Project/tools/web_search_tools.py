from __future__ import annotations

from typing import Any

from services.web_search_service import WebSearchService
from server import mcp

web_search_service = WebSearchService()


@mcp.tool()
def web_search(query: str, max_results: int = 5) -> list[dict[str, Any]]:
    """Search the web using the configured provider."""
    return web_search_service.search(query, max_results=max_results)


@mcp.tool()
def web_summarize_results(results: list[dict[str, Any]]) -> str:
    """Summarize search results."""
    return web_search_service.summarize_results(results)


@mcp.tool()
def web_compare_sources(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Compare multiple search results by title and source."""
    return web_search_service.compare_sources(results)
