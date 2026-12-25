import fitz
from docx import Document
from pathlib import Path


def extract_pdf_text(file_path):
    """Extract text from a PDF resume."""

    text = ""

    with fitz.open(file_path) as pdf:
        for page in pdf:
            text += page.get_text() + "\n"

    return text.strip()


def extract_docx_text(file_path):
    """Extract text from a Word resume."""

    document = Document(file_path)

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
    ]

    return "\n".join(paragraphs).strip()


def extract_resume_text(file_path):
    """Identify file type and extract resume text."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("Resume file not found.")

    extension = path.suffix.lower()

    if extension == ".pdf":
        text = extract_pdf_text(path)

    elif extension == ".docx":
        text = extract_docx_text(path)

    else:
        raise ValueError(
            "Only PDF and DOCX files are supported."
        )

    if not text:
        raise ValueError(
            "No readable text found in this resume."
        )

    return text

streamlit
sentence-transformers
scikit-learn
pandas
pymupdf
python-docx
