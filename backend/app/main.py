from fastapi import FastAPI, UploadFile, File, HTTPException, Path
from pydantic import BaseModel
from datetime import datetime, timezone

from app.database.chroma_connection import collection
from app.document_processing.text_extractor import extract_text
from app.document_processing.text_chunker import split_text
from app.document_processing.embedding_service import generate_embeddings
from app.document_processing.vector_store import store_chunks
from app.services.retrieval_service import search_documents
from app.services.answer_service import generate_answer
from app.database.mongodb import documents_collection
from app.database.mongodb import chat_collection
from app.database.chroma_connection import gemini_collection
from fastapi.middleware.cors import CORSMiddleware

class ChatRequest(BaseModel):
    question: str

app = FastAPI(
    title="AI RAG Assistant",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI RAG Assistant is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/chroma-status")
def chroma_status():
    return {
        "status": "connected",
        "collection": collection.name,
        "total_documents": collection.count()
    }

@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    allowed_extensions = ["pdf", "docx", "txt"]

    extension = file.filename.split(".")[-1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are allowed"
        )

    try:
        file_bytes = await file.read()

        # Step 1: Extract text
        extracted_text = extract_text(file_bytes, file.filename)

        # Step 2: Split text into chunks
        chunks = split_text(extracted_text)

        embeddings = generate_embeddings(chunks)

        storage_result = store_chunks(
            chunks=chunks,
            embeddings=embeddings,
            filename=file.filename,
            file_type=extension
        )

        document_record = {
            "document_id": storage_result["document_id"],
            "filename": file.filename,
            "file_type": extension,
            "text_length": len(extracted_text),
            "chunk_count": len(chunks),
            "uploaded_at": datetime.now(timezone.utc)
        }

        mongo_result = documents_collection.insert_one(document_record) 

        return {
            "filename": file.filename,
            "file_type": extension,
            "text_length": len(extracted_text),
            "chunk_count": len(chunks),
            "document_id": storage_result["document_id"],
            "stored_chunks": storage_result["stored_chunks"],
            "mongo_id": str(mongo_result.inserted_id),
            "message": "Document uploaded and stored successfully"
        }

    
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat/ask")
def ask_question(request: ChatRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        # Step 1: Search relevant document chunks
        search_results = search_documents(
            question=question,
            top_k=3
        )

        # Step 2: Generate AI answer
        result = generate_answer(
            question=question,
            search_results=search_results
        )

        chat_record = {
            "question": question,
            "answer": result["answer"],
            "sources": result["sources"],
            "created_at": datetime.now(timezone.utc)
        }

        mongo_result = chat_collection.insert_one(chat_record)

        return {
            "chat_id": str(mongo_result.inserted_id),
            "question": question,
            "answer": result["answer"],
            "sources": result["sources"],
            "message": "Answer generated and chat history saved"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@app.get("/chat/history")
def get_chat_history():

    chats = chat_collection.find().sort(
        "created_at", -1
    ).limit(50)

    history = []

    for chat in chats:
        history.append({
            "chat_id": str(chat["_id"]),
            "question": chat["question"],
            "answer": chat["answer"],
            "sources": chat["sources"],
            "created_at": chat["created_at"]
        })

    return {
        "total_chats": len(history),
        "history": history
    }

@app.get("/documents")
def get_documents():

    documents = documents_collection.find().sort(
        "uploaded_at", -1
    )

    document_list = []

    for document in documents:
        document_list.append({
            "document_id": document["document_id"],
            "filename": document["filename"],
            "file_type": document["file_type"],
            "text_length": document["text_length"],
            "chunk_count": document["chunk_count"],
            "uploaded_at": document["uploaded_at"]
        })

    return {
        "total_documents": len(document_list),
        "documents": document_list
    }

@app.delete("/documents/{document_id}")
def delete_document(document_id: str):

    # Check whether document exists in MongoDB
    document = documents_collection.find_one({
        "document_id": document_id
    })

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    # Delete associated chunks from ChromaDB
    gemini_collection.delete(
        where={"document_id": document_id}
    )

    # Delete document metadata from MongoDB
    documents_collection.delete_one({
        "document_id": document_id
    })

    return {
        "message": "Document deleted successfully",
        "filename": document["filename"],
        "document_id": document_id
    }