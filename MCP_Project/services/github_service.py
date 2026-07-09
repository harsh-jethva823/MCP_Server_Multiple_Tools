from __future__ import annotations

import os
from pathlib import Path
from typing import Any

try:
    from git import Repo
except ModuleNotFoundError:  # pragma: no cover - optional dependency
    Repo = None


class GitHubService:
    """A lightweight GitHub helper for local repository operations."""

    def __init__(self, token: str | None = None) -> None:
        self.token = token or os.getenv("GITHUB_TOKEN")

    def clone_repository(self, repo_url: str, destination: str) -> dict[str, Any]:
        """Clone a repository into the target directory."""
        if Repo is None:
            raise RuntimeError("GitPython is required to clone repositories")
        if not repo_url or not destination:
            raise ValueError("repo_url and destination are required")
        destination_path = Path(destination)
        destination_path.parent.mkdir(parents=True, exist_ok=True)
        if destination_path.exists():
            raise FileExistsError(f"Destination already exists: {destination}")
        Repo.clone_from(repo_url, destination_path)
        return {"repo_url": repo_url, "destination": str(destination_path), "status": "cloned"}

    def analyze_repository(self, repo_path: str) -> dict[str, Any]:
        """Inspect a local repository and return basic metadata."""
        if Repo is None:
            raise RuntimeError("GitPython is required to analyze repositories")
        path = Path(repo_path)
        if not path.exists():
            raise FileNotFoundError(repo_path)
        if not (path / ".git").exists():
            raise ValueError("The path is not a Git repository")
        repo = Repo(path)
        return {
            "repo_path": str(path),
            "active_branch": str(repo.active_branch),
            "remotes": [remote.name for remote in repo.remotes],
            "commit_count": len(list(repo.iter_commits())),
        }

    def read_repository_structure(self, repo_path: str, max_items: int = 20) -> list[dict[str, Any]]:
        """Return a shallow directory listing for the repository."""
        path = Path(repo_path)
        if not path.exists():
            raise FileNotFoundError(repo_path)
        entries = []
        for child in sorted(path.iterdir(), key=lambda item: item.name.lower()):
            entries.append({"name": child.name, "is_dir": child.is_dir()})
            if len(entries) >= max_items:
                break
        return entries

    def git_status(self, repo_path: str) -> dict[str, Any]:
        """Return the status of the repository working tree."""
        if Repo is None:
            raise RuntimeError("GitPython is required to inspect Git status")
        path = Path(repo_path)
        if not path.exists():
            raise FileNotFoundError(repo_path)
        repo = Repo(path)
        return {
            "branch": str(repo.active_branch),
            "modified": [item.a_path for item in repo.index.diff(None)],
            "untracked": repo.untracked_files,
        }

    def git_commit(self, repo_path: str, message: str) -> dict[str, Any]:
        """Create a commit for all staged changes."""
        if Repo is None:
            raise RuntimeError("GitPython is required to create commits")
        path = Path(repo_path)
        if not path.exists():
            raise FileNotFoundError(repo_path)
        repo = Repo(path)
        if not repo.is_dirty(untracked_files=True):
            return {"status": "nothing_to_commit"}
        repo.git.add(A=True)
        repo.index.commit(message)
        return {"status": "committed", "message": message}
