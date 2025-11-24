import io
from pathlib import Path

from pypdf import PdfReader
import docx


def _extract_pdf(data: bytes) -> str:
    reader = PdfReader(io.BytesIO(data))
    text_parts = []
    for page in reader.pages:
        text_parts.append(page.extract_text() or "")
    return "\n".join(text_parts)


def _extract_docx(data: bytes) -> str:
    doc = docx.Document(io.BytesIO(data))
    return "\n".join(p.text for p in doc.paragraphs)


def _extract_txt(data: bytes) -> str:
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("latin-1", errors="ignore")


def extract_text_from_file(filename: str, data: bytes) -> str:
    """
    Detect file type based on extension and extract text.
    Supports: .pdf, .docx, .txt (fallback).
    """
    ext = Path(filename).suffix.lower()

    if ext == ".pdf":
        return _extract_pdf(data)
    if ext == ".docx":
        return _extract_docx(data)
    # default: treat as plain text
    return _extract_txt(data)
