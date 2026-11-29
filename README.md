# AI Knowledge Assistant – RAG

An AI-powered Knowledge Assistant that allows users to upload documents and ask questions based on their content. It uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information and generate context-aware answers using Google Gemini.

## Features

- Upload PDF, DOCX, and TXT documents.
- Extract and split document text into smaller chunks.
- Generate embeddings using Google Gemini.
- Store and retrieve document vectors using ChromaDB.
- Ask questions and receive AI-generated answers based on uploaded documents.
- Display source information for generated answers.
- Store document metadata and chat history in MongoDB Atlas.
- View previous conversations and start new chats.
- Delete uploaded documents.

## Technology Stack

### Frontend
- Angular
- TypeScript
- HTML
- CSS

### Backend
- Python
- FastAPI
- Pydantic

### AI and RAG
- Google Gemini API
- Gemini Embedding Model
- LangChain Text Splitters

### Databases
- MongoDB Atlas – Document metadata and chat history.
- ChromaDB – Vector storage and similarity search.

### Infrastructure
- Docker – ChromaDB containerization.

## Architecture

```mermaid
flowchart TD
    A["User"] --> B["Angular Frontend"]
    B --> C["FastAPI Backend"]

    C --> D["Document Processing"]
    D --> E["Text Extraction"]
    E --> F["Text Chunking"]
    F --> G["Gemini Embeddings"]
    G --> H[("ChromaDB Vector Store")]
    D --> I[("MongoDB Atlas<br/>Document Metadata")]

    C --> J["User Question"]
    J --> K["Question Embedding"]
    K --> L["Similarity Search"]
    L --> H
    H --> M["Relevant Document Chunks"]
    M --> N["Gemini LLM"]
    N --> O["Generated Answer + Sources"]
    O --> B
    O --> P[("MongoDB Atlas<br/>Chat History")]
```

## How It Works

1. The user uploads a document through the Angular frontend.
2. FastAPI receives the uploaded document and extracts its text.
3. The extracted text is divided into smaller chunks.
4. Google Gemini generates embeddings for each chunk.
5. ChromaDB stores the generated embeddings and associated text.
6. MongoDB Atlas stores document metadata.
7. When a user asks a question, the backend generates an embedding for the question.
8. ChromaDB performs similarity search to retrieve relevant document chunks.
9. Google Gemini generates an answer using the retrieved context.
10. The generated answer, source information, and chat history are stored in MongoDB.

## Project Structure

```text
ai-rag-assistant/
│
├── backend/
│   ├── app/
│   │   ├── database/
│   │   ├── document_processing/
│   │   ├── services/
│   │   ├── config.py
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── angular.json
│
├── .gitignore
└── README.md
```

## Prerequisites

Make sure the following tools and accounts are installed or available:

- Python 3.10+
- Node.js and npm
- Angular CLI
- Docker Desktop
- MongoDB Atlas account
- Google Gemini API key

## Configuration

Create a `.env` file inside the `backend` directory.

Add the following environment variables:

```env
MONGODB_URI=your_mongodb_connection_string
MONGODB_DATABASE=ai_rag_assistant
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your actual credentials.

## Backend Setup

Open a terminal and navigate to the backend directory.

```powershell
cd backend
```

Create a Python virtual environment:

```powershell
python -m venv venv
```

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required dependencies:

```powershell
pip install -r requirements.txt
```

Start the FastAPI server:

```powershell
uvicorn app.main:app --reload --port 8001
```

**Backend API:**

http://127.0.0.1:8001

**Swagger API Documentation:**

http://127.0.0.1:8001/docs

## ChromaDB Setup

Start ChromaDB using Docker:

```powershell
docker run -d --name chromadb -p 8000:8000 -v chroma_data:/data chromadb/chroma
```

ChromaDB runs at:

http://localhost:8000

## Frontend Setup

Open another terminal and navigate to the frontend directory:

```powershell
cd frontend
```

Install the dependencies:

```powershell
npm install
```

Start the Angular development server:

```powershell
ng serve
```

Open the application in your browser:

http://localhost:4200

## Environment Variables and Security

- Never commit your actual `.env` file to GitHub.
- Add `.env` and virtual environment folders to `.gitignore`.
- Keep API keys and database credentials private.
- Use environment variables to manage sensitive configuration.
- Configure your own Gemini API key and MongoDB connection string before running the application.

## Future Improvements

- User authentication and authorization.
- Support for additional document formats.
- Improved document processing and OCR support.
- Streaming AI responses.
- Enhanced document management and chat experience.
- Better retrieval accuracy using advanced search techniques.
- Support for multiple users and isolated document collections.

## Author

Developed as a full-stack AI project using Angular, FastAPI, Google Gemini, MongoDB Atlas, and ChromaDB.

---

**Built with Angular, Python, FastAPI, Google Gemini, MongoDB Atlas, and ChromaDB.**