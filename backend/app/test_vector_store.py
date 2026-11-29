from app.database.chroma_connection import gemini_collection

document_id = "837442ec-74ce-4918-9cf0-9e5a2a849ad5"

results = gemini_collection.get(
    where={"document_id": document_id},
    include=["documents", "metadatas"]
)

print("Total chunks stored:", len(results["ids"]))

for index, chunk in enumerate(results["documents"]):
    print(f"\nChunk {index + 1}:")
    print(chunk[:150])

print("\nMetadata:")
print(results["metadatas"][0])