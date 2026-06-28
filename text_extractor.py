import re

import fitz
from docx import Document


def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_pdf(file):
    text = ""

    if hasattr(file, "read"):
        pdf = fitz.open(stream=file.read(), filetype="pdf")
    else:
        pdf = fitz.open(file)

    for page in pdf:
        text += page.get_text()

    pdf.close()
    return clean_text(text)


def extract_docx(file):
    text = ""
    doc = Document(file)

    for p in doc.paragraphs:
        text += p.text + "\n"

    return clean_text(text)


def extract_text(file):
    name = file.name.lower()

    if name.endswith(".pdf"):
        return extract_pdf(file)
    elif name.endswith(".docx"):
        return extract_docx(file)
    else:
        raise ValueError("Only PDF or DOCX supported")