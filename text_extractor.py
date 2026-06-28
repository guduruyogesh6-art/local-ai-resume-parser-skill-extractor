import re


def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def import_fitz():
    try:
        import fitz
    except ModuleNotFoundError as exc:
        raise RuntimeError(
            "The 'fitz' module is provided by PyMuPDF, which is not installed. "
            "Install dependencies with: python -m pip install -r requirements.txt"
        ) from exc

    return fitz


def import_document():
    try:
        from docx import Document
    except ModuleNotFoundError as exc:
        raise RuntimeError(
            "The 'docx' module is provided by python-docx, which is not installed. "
            "Install dependencies with: python -m pip install -r requirements.txt"
        ) from exc

    return Document


def extract_pdf(file):
    text = ""
    fitz = import_fitz()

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
    Document = import_document()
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
