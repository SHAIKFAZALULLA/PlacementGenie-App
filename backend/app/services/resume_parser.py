from pathlib import Path

import fitz
from docx import Document


def extract_pdf_text(file_path: str) -> str:
    document = fitz.open(file_path)

    try:
        pages: list[str] = []

        for page in document:
            text = page.get_text("text")

            if text:
                pages.append(text)

        return "\n".join(pages).strip()

    finally:
        document.close()


def extract_docx_text(file_path: str) -> str:
    document = Document(file_path)

    paragraphs: list[str] = []

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()

        if text:
            paragraphs.append(text)

    return "\n".join(paragraphs).strip()


def extract_resume_text(
    file_path: str,
    file_type: str,
) -> str:
    extension = Path(file_path).suffix.lower()

    if file_type == "pdf" or extension == ".pdf":
        return extract_pdf_text(file_path)

    if file_type == "docx" or extension == ".docx":
        return extract_docx_text(file_path)

    raise ValueError(
        "Unsupported resume file format."
    )