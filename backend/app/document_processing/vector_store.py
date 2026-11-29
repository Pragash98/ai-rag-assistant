from uuid import uuid4
from app.database.chroma_connection import gemini_collection

def store_chunks(chunks, embeddings, filename, file_type):

    document_id = str(uuid4())

    ids = []
    metadatas = []

    for index in range(len(chunks)):
        ids.append(f"{document_id}_{index}")

        metadatas.append({
            "document_id": document_id,
            "filename": filename,
            "file_type": file_type,
            "chunk_index": index
        })

    gemini_collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return {
        "document_id": document_id,
        "stored_chunks": len(chunks)
    }