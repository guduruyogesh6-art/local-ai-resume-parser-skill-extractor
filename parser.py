import os
import re

import fitz  # PyMuPDF
from docx import Document


def extract_pdf(file):
    """
    Extract text from a PDF file.
    Accepts either a file path or a Streamlit UploadedFile object.
    """
    text = ""

    try:
        if hasattr(file, "read"):  # Streamlit UploadedFile
            pdf = fitz.open(stream=file.read(), filetype="pdf")
        else:  # File path
            pdf = fitz.open(file)

        for page in pdf:
            text += page.get_text()

        pdf.close()

    except Exception as e:
        print(f"Error reading PDF: {e}")

    return clean_text(text)


def extract_docx(file):
    """
    Extract text from a DOCX file.
    Accepts either a file path or a Streamlit UploadedFile object.
    """
    text = ""

    try:
        doc = Document(file)

        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

    except Exception as e:
        print(f"Error reading DOCX: {e}")

    return clean_text(text)


def clean_text(text):
    """
    Clean extracted text.
    """

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # Remove blank lines
    text = text.strip()

    return text


def extract_text(file):
    """
    Detect file type automatically and extract text.
    """

    filename = file.name.lower() if hasattr(file, "name") else file.lower()

    if filename.endswith(".pdf"):
        return extract_pdf(file)

    elif filename.endswith(".docx"):
        return extract_docx(file)

    else:
        raise ValueError("Unsupported file format. Please upload a PDF or DOCX file.")


# ----------------------------
# Testing
# ----------------------------
if __name__ == "__main__":

    path = input("Enter resume path: ")

    if os.path.exists(path):

        text = extract_text(path)

        print("\n--------- Extracted Text ---------\n")
        print(text[:3000])

    else:
        print("File not found.")