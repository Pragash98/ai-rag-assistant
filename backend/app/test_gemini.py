from google import genai
from app.config import GEMINI_API_KEY

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

# Send a prompt to Gemini
response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents="Explain what RAG is in simple words."
)

print("\nGemini connected successfully!")
print("\nAI Response:")
print(response.text)

client.close()