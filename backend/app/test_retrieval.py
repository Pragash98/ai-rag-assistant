from app.services.retrieval_service import search_documents

question = "How much interest will I get if I deposit 5000?"

results = search_documents(question, top_k=3)

print("Question:", question)
print("\nRelevant document chunks:\n")

for index, document in enumerate(results["documents"][0]):
    print(f"Result {index + 1}:")
    print(document)
    print("\nMetadata:")
    print(results["metadatas"][0][index])
    print("-" * 50)