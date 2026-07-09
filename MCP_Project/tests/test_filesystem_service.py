from __future__ import annotations

from pathlib import Path

from services.filesystem_service import FileSystemService


def test_filesystem_round_trip(tmp_path: Path) -> None:
    service = FileSystemService()
    target = tmp_path / "demo.txt"
    write_result = service.write_file(str(target), "hello world")
    assert write_result["status"] == "written"

    contents = service.read_file(str(target))
    assert contents == "hello world"

    folder = tmp_path / "nested"
    created = service.create_folder(str(folder))
    assert created["status"] == "created"

    renamed = service.rename_file(str(target), str(tmp_path / "renamed.txt"))
    assert renamed["status"] == "renamed"

    listed = service.list_directory(str(tmp_path))
    assert any(item["name"] == "renamed.txt" for item in listed)

    moved = service.move_path(str(tmp_path / "renamed.txt"), str(folder / "renamed.txt"))
    assert moved["status"] == "moved"

    deleted = service.delete_path(str(folder))
    assert deleted["status"] == "deleted"
