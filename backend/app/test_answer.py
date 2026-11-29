from app.services.retrieval_service import search_documents
from app.services.answer_service import generate_answer

question = "How much interest will I get if I deposit 5000?"

# Step 1: Retrieve relevant document chunks
search_results = search_documents(question, top_k=3)

# Step 2: Generate an answer using Gemini
result = generate_answer(question, search_results)

print("\nQuestion:")
print(question)

print("\nAI Answer:")
print(result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(source)