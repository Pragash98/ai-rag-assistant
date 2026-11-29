from pypdf import PdfReader
from docx import Document
from io import BytesIO


def extract_text(file_bytes: bytes, filename: str):

    extension = filename.split(".")[-1].lower()

    if extension == "pdf":

        pdf = PdfReader(BytesIO(file_bytes))

        text = ""

        for page in pdf.pages:
            text += page.extract_text() or ""

        return text

    elif extension == "docx":

        doc = Document(BytesIO(file_bytes))

        text = "\n".join(
            paragraph.text for paragraph in doc.paragraphs
        )

        return text

    elif extension == "txt":

        return file_bytes.decode("utf-8")

    else:
        raise ValueError("Unsupported file format")
