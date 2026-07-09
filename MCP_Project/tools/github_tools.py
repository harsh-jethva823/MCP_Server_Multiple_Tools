from __future__ import annotations

from typing import Any

from services.github_service import GitHubService
from server import mcp

github_service = GitHubService()


@mcp.tool()
def github_clone_repository(repo_url: str, destination: str) -> dict[str, Any]:
    """Clone a repository into the specified destination."""
    return github_service.clone_repository(repo_url, destination)


@mcp.tool()
def github_analyze_repository(repo_path: str) -> dict[str, Any]:
    """Analyze a local Git repository."""
    return github_service.analyze_repository(repo_path)


@mcp.tool()
def github_read_repository_structure(repo_path: str, max_items: int = 20) -> list[dict[str, Any]]:
    """Read the top-level structure of a repository."""
    return github_service.read_repository_structure(repo_path, max_items=max_items)


@mcp.tool()
def github_git_status(repo_path: str) -> dict[str, Any]:
    """Return the Git status for a repository."""
    return github_service.git_status(repo_path)


@mcp.tool()
def github_git_commit(repo_path: str, message: str) -> dict[str, Any]:
    """Commit tracked changes in a repository."""
    return github_service.git_commit(repo_path, message)
