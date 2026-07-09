from __future__ import annotations

from pathlib import Path

from services.document_service import DocumentService


def test_document_summary_and_extraction(tmp_path: Path) -> None:
    service = DocumentService()
    file_path = tmp_path / "notes.txt"
    file_path.write_text("Please complete the proposal by July 15, 2026. Review the budget and send the final version.", encoding="utf-8")

    result = service.read_document(str(file_path))
    assert result["format"] == "txt"
    assert "proposal" in result["text"].lower()

    summary = service.summarize_document(result["text"])
    assert "proposal" in summary.lower()

    deadlines = service.extract_deadlines(result["text"])
    assert deadlines

    action_items = service.extract_action_items(result["text"])
    assert action_items
