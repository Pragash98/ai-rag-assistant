from io import BytesIO
from docx import Document
from reportlab.pdfgen import canvas

from app.document_processing.text_extractor import extract_text

# Test 3: PDF file
pdf_buffer = BytesIO()

pdf = canvas.Canvas(pdf_buffer)
pdf.drawString(100, 750, "RAG stands for Retrieval Augmented Generation.")
pdf.drawString(100, 720, "ChromaDB stores document embeddings.")
pdf.save()

pdf_result = extract_text(pdf_buffer.getvalue(), "sample.pdf")

print("\nPDF Result:")
print(pdf_result)
