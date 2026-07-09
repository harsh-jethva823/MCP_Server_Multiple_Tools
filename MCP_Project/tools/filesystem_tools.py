from __future__ import annotations

from typing import Any

from services.filesystem_service import FileSystemService
from server import mcp

filesystem_service = FileSystemService()


@mcp.tool()
def filesystem_read_file(file_path: str) -> str:
    """Read a text file."""
    return filesystem_service.read_file(file_path)


@mcp.tool()
def filesystem_write_file(file_path: str, content: str) -> dict[str, Any]:
    """Write content to a text file."""
    return filesystem_service.write_file(file_path, content)


@mcp.tool()
def filesystem_create_folder(folder_path: str) -> dict[str, Any]:
    """Create a folder."""
    return filesystem_service.create_folder(folder_path)


@mcp.tool()
def filesystem_rename_file(old_path: str, new_path: str) -> dict[str, Any]:
    """Rename a file or folder."""
    return filesystem_service.rename_file(old_path, new_path)


@mcp.tool()
def filesystem_delete_path(target_path: str) -> dict[str, Any]:
    """Delete a file or folder."""
    return filesystem_service.delete_path(target_path)


@mcp.tool()
def filesystem_move_path(source_path: str, destination_path: str) -> dict[str, Any]:
    """Move a file or folder."""
    return filesystem_service.move_path(source_path, destination_path)


@mcp.tool()
def filesystem_list_directory(directory_path: str) -> list[dict[str, Any]]:
    """List the contents of a directory."""
    return filesystem_service.list_directory(directory_path)
