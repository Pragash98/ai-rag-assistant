from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_embeddings(texts: list[str]):

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts,
        config={
            "output_dimensionality": 768
        }
    )

    embeddings = [
        embedding.values
        for embedding in response.embeddings
    ]

    return embeddings
