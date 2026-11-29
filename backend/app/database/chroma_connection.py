import chromadb

client = chromadb.HttpClient(host="localhost", port=8000)

collection = client.get_or_create_collection(name="documents")

gemini_collection = client.get_or_create_collection(
    name="gemini_documents",
    metadata={"hnsw:space": "cosine"}
)

print("ChromaDB connected successfully!")
print("Existing collection:", collection.name)
print("Gemini collection:", gemini_collection.name)