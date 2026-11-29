import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGODB_URI")

client = MongoClient(MONGO_URI)

db = client[os.getenv("MONGODB_DATABASE")]

# Test connection
client.admin.command("ping")

print("MongoDB Atlas Connected Successfully!")

documents_collection = db["documents"]
chat_collection = db["chat_history"]