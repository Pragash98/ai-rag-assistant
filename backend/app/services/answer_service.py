from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_answer(question: str, search_results: dict):

    documents = search_results["documents"][0]
    metadatas = search_results["metadatas"][0]

    context = ""

    for index, document in enumerate(documents):
        context += f"\nSource {index + 1}:\n{document}\n"

    prompt = f"""
    You are a helpful AI Knowledge Assistant.

    Answer the user's question using ONLY the provided document context.

    Rules:
    1. Do not make up information.
    2. If the answer is not available in the context, say:
       "I couldn't find this information in the uploaded documents."
    3. Explain the answer clearly and simply.

    Document Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt
    )

    sources = [
        {
            "filename": metadata["filename"],
            "chunk_index": metadata["chunk_index"]
        }
        for metadata in metadatas
    ]

    return {
        "answer": response.text,
        "sources": sources
    }