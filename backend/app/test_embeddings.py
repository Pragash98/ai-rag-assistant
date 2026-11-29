from app.document_processing.embedding_service import generate_embeddings

texts = [
    "RAG combines document search with AI generation.",
    "Angular is a frontend framework.",
    "Python is used for backend development."
]

embeddings = generate_embeddings(texts)

print("Embedding test successful!")
print("Number of embeddings:", len(embeddings))
print("Dimensions of each embedding:", len(embeddings[0]))
print("First 5 values:", embeddings[0][:5])