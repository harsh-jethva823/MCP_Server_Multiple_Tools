from __future__ import annotations

import os
from typing import Any

import requests


class WebSearchService:
    """A configurable web search service with a simple provider abstraction."""

    def __init__(self, provider: str | None = None, api_key: str | None = None) -> None:
        self.provider = provider or os.getenv("SEARCH_PROVIDER", "duckduckgo")
        self.api_key = api_key or os.getenv("SEARCH_API_KEY")

    def search(self, query: str, max_results: int = 5) -> list[dict[str, Any]]:
        """Search the web using the configured provider."""
        if not query.strip():
            raise ValueError("query must not be empty")
        if self.provider.lower() == "duckduckgo":
            return self._duckduckgo_search(query, max_results=max_results)
        if self.provider.lower() == "serpapi":
            return self._serpapi_search(query, max_results=max_results)
        raise ValueError(f"Unsupported search provider: {self.provider}")

    def summarize_results(self, results: list[dict[str, Any]]) -> str:
        """Create a concise summary from search results."""
        if not results:
            return "No results found."
        summaries = [f"- {item.get('title', 'Untitled')}: {item.get('snippet', '')}" for item in results[:3]]
        return "\n".join(summaries)

    def compare_sources(self, results: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Compare multiple search results by title and source."""
        comparison = []
        for item in results:
            comparison.append({
                "title": item.get("title", "Untitled"),
                "source": item.get("source", "unknown"),
                "snippet": item.get("snippet", ""),
            })
        return comparison

    def _duckduckgo_search(self, query: str, max_results: int) -> list[dict[str, Any]]:
        url = "https://duckduckgo.com/html/"
        response = requests.get(url, params={"q": query}, timeout=10)
        response.raise_for_status()
        results: list[dict[str, Any]] = []
        for item in response.text.split("<a rel=\"nofollow\" class=\"result__a\""):
            if "href=" in item and "result__title" in item:
                title = self._strip_tags(item.split("result__title>", 1)[1].split("</a>", 1)[0]) if "result__title>" in item else "Untitled"
                results.append({"title": title, "source": self.provider, "snippet": "Search result from DuckDuckGo"})
                if len(results) >= max_results:
                    break
        return results

    def _serpapi_search(self, query: str, max_results: int) -> list[dict[str, Any]]:
        if not self.api_key:
            raise ValueError("SERPAPI_API_KEY is required for the serpapi provider")
        url = "https://serpapi.com/search"
        response = requests.get(url, params={"q": query, "api_key": self.api_key}, timeout=10)
        response.raise_for_status()
        payload = response.json()
        organic = payload.get("organic_results", [])
        return [
            {"title": item.get("title", "Untitled"), "source": item.get("source", self.provider), "snippet": item.get("snippet", "")}
            for item in organic[:max_results]
        ]

    def _strip_tags(self, text: str) -> str:
        return " ".join(text.replace("&quot;", '"').split())
