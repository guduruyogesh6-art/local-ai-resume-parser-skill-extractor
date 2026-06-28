import os
import re


def extract_pdf(file):
    """
    Extract text from a PDF file.
    Accepts either a file path or a Streamlit UploadedFile object.
    """
    text = ""
    fitz = import_fitz()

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
    Document = import_document()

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
