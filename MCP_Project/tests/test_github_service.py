from __future__ import annotations

from pathlib import Path

from services.github_service import GitHubService


def test_analyze_repository_and_status(tmp_path: Path) -> None:
    repo_path = tmp_path / "sample-repo"
    repo_path.mkdir()
    (repo_path / ".git").mkdir()
    (repo_path / "README.md").write_text("demo", encoding="utf-8")

    service = GitHubService()
    try:
        analysis = service.analyze_repository(str(repo_path))
    except RuntimeError as exc:
        assert "GitPython" in str(exc)
    else:
        assert analysis["repo_path"] == str(repo_path)
        assert analysis["commit_count"] >= 1

    try:
        status = service.git_status(str(repo_path))
    except RuntimeError as exc:
        assert "GitPython" in str(exc)
    else:
        assert status["branch"]
        assert status["modified"] == []

    structure = service.read_repository_structure(str(repo_path), max_items=10)
    assert any(item["name"] == "README.md" for item in structure)
