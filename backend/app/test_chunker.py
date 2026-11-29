
from app.document_processing.text_chunker import split_text

sample_text = """
RAG stands for Retrieval-Augmented Generation.

RAG combines information retrieval with AI generation.
It allows AI models to answer questions using external documents.

ChromaDB is a vector database.
It stores embeddings and helps retrieve relevant information.

Gemini is Google's AI model.
It can generate answers based on the retrieved document content.
"""

chunks = split_text(sample_text)

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks):
    print(f"\nChunk {index + 1}:")
    print(chunk)
