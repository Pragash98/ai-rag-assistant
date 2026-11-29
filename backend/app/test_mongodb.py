from app.database.mongodb import documents_collection

documents = documents_collection.find()

print("Documents stored in MongoDB:\n")

for document in documents:
    print("Filename:", document["filename"])
    print("Document ID:", document["document_id"])
    print("File Type:", document["file_type"])
    print("Chunk Count:", document["chunk_count"])
    print("Uploaded At:", document["uploaded_at"])
    print("-" * 50)