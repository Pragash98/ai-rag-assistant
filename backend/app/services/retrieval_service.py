from app.document_processing.embedding_service import generate_embeddings
from app.database.chroma_connection import gemini_collection


def search_documents(question: str, top_k: int = 3):

    # Convert the question into an embedding
    question_embedding = generate_embeddings([question])[0]

    # Search ChromaDB for similar chunks
    results = gemini_collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )

    return results