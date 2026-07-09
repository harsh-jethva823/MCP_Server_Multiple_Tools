from __future__ import annotations

from typing import Any

from services.document_service import DocumentService
from server import mcp

document_service = DocumentService()


@mcp.tool()
def document_read_file(file_path: str) -> dict[str, Any]:
    """Read a supported document file and return its extracted text."""
    return document_service.read_document(file_path)


@mcp.tool()
def document_summarize_document(text: str, max_sentences: int = 3) -> str:
    """Create a short summary for a document's content."""
    return document_service.summarize_document(text, max_sentences=max_sentences)


@mcp.tool()
def document_extract_key_points(text: str) -> list[str]:
    """Extract key points from document text."""
    return document_service.extract_key_points(text)


@mcp.tool()
def document_extract_deadlines(text: str) -> list[str]:
    """Extract likely deadlines from document text."""
    return document_service.extract_deadlines(text)


@mcp.tool()
def document_extract_action_items(text: str) -> list[str]:
    """Extract action items from document text."""
    return document_service.extract_action_items(text)
