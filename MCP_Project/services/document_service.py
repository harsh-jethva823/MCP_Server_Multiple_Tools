from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any

try:
    import pandas as pd
except ModuleNotFoundError:  # pragma: no cover - optional dependency
    pd = None

try:
    from docx import Document as DocxDocument
except ModuleNotFoundError:  # pragma: no cover - optional dependency
    DocxDocument = None

try:
    from pypdf import PdfReader
except ModuleNotFoundError:  # pragma: no cover - optional dependency
    PdfReader = None


class DocumentService:
    """Service for reading and analyzing common document formats."""

    def read_document(self, file_path: str) -> dict[str, Any]:
        """Read a supported document and return extracted text plus metadata."""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        suffix = path.suffix.lower()
        if suffix == ".txt":
            return self._read_text(path)
        if suffix == ".pdf":
            return self._read_pdf(path)
        if suffix == ".docx":
            return self._read_docx(path)
        if suffix == ".csv":
            return self._read_csv(path)
        if suffix == ".xlsx":
            return self._read_xlsx(path)
        raise ValueError(f"Unsupported file format: {suffix}")

    def summarize_document(self, text: str, max_sentences: int = 3) -> str:
        """Create a short summary of the document text."""
        sentences = [segment.strip() for segment in re.split(r"(?<=[.!?])\s+", text) if segment.strip()]
        if not sentences:
            return "No text available."
        return " ".join(sentences[:max_sentences])

    def extract_key_points(self, text: str) -> list[str]:
        """Extract key points from document text using simple heuristics."""
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        return [line for line in lines if len(line.split()) > 3][:5]

    def extract_deadlines(self, text: str) -> list[str]:
        """Extract likely deadlines from text using a date regex."""
        return re.findall(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4}\b", text)

    def extract_action_items(self, text: str) -> list[str]:
        """Extract action items from text based on common imperative patterns."""
        patterns = re.findall(r"\b(?:please|need to|must|should|todo|action|complete)\b[^.]*", text, flags=re.IGNORECASE)
        return [item.strip() for item in patterns if item.strip()][:5]

    def _read_text(self, path: Path) -> dict[str, Any]:
        return {"file_path": str(path), "format": "txt", "text": path.read_text(encoding="utf-8")}

    def _read_pdf(self, path: Path) -> dict[str, Any]:
        if PdfReader is None:
            raise RuntimeError("pypdf is required to read PDF files")
        reader = PdfReader(str(path))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        return {"file_path": str(path), "format": "pdf", "text": text}

    def _read_docx(self, path: Path) -> dict[str, Any]:
        if DocxDocument is None:
            raise RuntimeError("python-docx is required to read DOCX files")
        document = DocxDocument(str(path))
        text = "\n".join(paragraph.text for paragraph in document.paragraphs if paragraph.text)
        return {"file_path": str(path), "format": "docx", "text": text}

    def _read_csv(self, path: Path) -> dict[str, Any]:
        with path.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.reader(handle))
        return {"file_path": str(path), "format": "csv", "text": "\n".join(" | ".join(row) for row in rows)}

    def _read_xlsx(self, path: Path) -> dict[str, Any]:
        if pd is None:
            raise RuntimeError("pandas and openpyxl are required to read XLSX files")
        data_frame = pd.read_excel(path)
        return {"file_path": str(path), "format": "xlsx", "text": data_frame.to_string(index=False)}
