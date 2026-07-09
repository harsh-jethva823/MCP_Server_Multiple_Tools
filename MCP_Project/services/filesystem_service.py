from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any


class FileSystemService:
    """Utility service for common filesystem operations."""

    def read_file(self, file_path: str) -> str:
        """Read a text file and return its contents."""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(file_path)
        return path.read_text(encoding="utf-8")

    def write_file(self, file_path: str, content: str) -> dict[str, Any]:
        """Write content to a text file."""
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return {"file_path": str(path), "status": "written"}

    def create_folder(self, folder_path: str) -> dict[str, Any]:
        """Create a folder and any missing parent folders."""
        path = Path(folder_path)
        path.mkdir(parents=True, exist_ok=True)
        return {"folder_path": str(path), "status": "created"}

    def rename_file(self, old_path: str, new_path: str) -> dict[str, Any]:
        """Rename a file or folder."""
        source = Path(old_path)
        target = Path(new_path)
        if not source.exists():
            raise FileNotFoundError(old_path)
        source.rename(target)
        return {"old_path": str(source), "new_path": str(target), "status": "renamed"}

    def delete_path(self, target_path: str) -> dict[str, Any]:
        """Delete a file or folder."""
        path = Path(target_path)
        if not path.exists():
            raise FileNotFoundError(target_path)
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink()
        return {"path": str(path), "status": "deleted"}

    def move_path(self, source_path: str, destination_path: str) -> dict[str, Any]:
        """Move a file or folder to a new location."""
        source = Path(source_path)
        destination = Path(destination_path)
        if not source.exists():
            raise FileNotFoundError(source_path)
        shutil.move(str(source), str(destination))
        return {"source_path": str(source), "destination_path": str(destination), "status": "moved"}

    def list_directory(self, directory_path: str) -> list[dict[str, Any]]:
        """List the children of a directory."""
        path = Path(directory_path)
        if not path.exists():
            raise FileNotFoundError(directory_path)
        if not path.is_dir():
            raise NotADirectoryError(directory_path)
        return [
            {"name": child.name, "path": str(child), "is_dir": child.is_dir()}
            for child in sorted(path.iterdir(), key=lambda item: item.name.lower())
        ]
