\# AI Knowledge Assistant – RAG



An AI-powered Knowledge Assistant that allows users to upload documents and ask questions based on their content. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate context-aware answers using Google Gemini.



\## Features



\- Upload PDF, DOCX, and TXT documents.

\- Extract and split document text into smaller chunks.

\- Generate embeddings using Google Gemini.

\- Store and retrieve document vectors using ChromaDB.

\- Ask questions and receive AI-generated answers based on uploaded documents.

\- Display source information for generated answers.

\- Store document metadata and chat history in MongoDB Atlas.

\- View previous conversations and start new chats.

\- Delete uploaded documents.



\## Technology Stack



\### Frontend

\- Angular

\- TypeScript

\- HTML

\- CSS



\### Backend

\- Python

\- FastAPI

\- Pydantic



\### AI and RAG

\- Google Gemini API

\- Gemini Embedding Model

\- LangChain Text Splitters



\### Databases

\- MongoDB Atlas – document metadata and chat history

\- ChromaDB – vector storage and similarity search



\### Infrastructure

\- Docker – ChromaDB container



\## Architecture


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



1\. User uploads a document through the Angular frontend.

2\. FastAPI extracts the document text.

3\. Text is divided into smaller chunks.

4\. Gemini generates embeddings for each chunk.

5\. ChromaDB stores the embeddings.

6\. MongoDB stores document metadata.

7\. When a user asks a question, the backend generates a question embedding.

8\. ChromaDB retrieves relevant document chunks.

9\. Gemini generates an answer using the retrieved context.

10\. The answer and chat history are stored in MongoDB.



\## Project Structure



```text

ai-rag-assistant/

├── backend/

│   ├── app/

│   │   ├── database/

│   │   ├── document\_processing/

│   │   ├── services/

│   │   ├── config.py

│   │   └── main.py

│   ├── requirements.txt

│   └── .env

├── frontend/

│   ├── src/

│   ├── package.json

│   └── angular.json

├── .gitignore

└── README.md

```



\## Prerequisites



\- Python 3.10+

\- Node.js and npm

\- Angular CLI

\- Docker Desktop

\- MongoDB Atlas account

\- Google Gemini API key



\## Configuration



Create a `.env` file inside the `backend` directory.



Add the following environment variables:



```env

MONGODB\_URI=your\_mongodb\_connection\_string

MONGODB\_DATABASE=ai\_rag\_assistant

GEMINI\_API\_KEY=your\_gemini\_api\_key

```



Replace the placeholder values with your own credentials.



\## Backend Setup



Open a terminal:



```powershell

cd backend



python -m venv venv



.\\venv\\Scripts\\Activate.ps1



pip install -r requirements.txt



uvicorn app.main:app --reload --port 8001

```



Backend API:



`http://127.0.0.1:8001`



Swagger documentation:



`http://127.0.0.1:8001/docs`



\## ChromaDB Setup



Start ChromaDB using Docker:



```powershell

docker run -d --name chromadb -p 8000:8000 -v chroma\_data:/data chromadb/chroma

```



ChromaDB runs at:



`http://localhost:8000`



\## Frontend Setup



Open another terminal:



```powershell

cd frontend



npm install



ng serve

```



Open the application:



`http://localhost:4200`



\## Environment Variables and Security



\- Never commit your actual `.env` file.

\- Keep API keys and database credentials private.

\- Configure your own Gemini API key and MongoDB connection string before running the application.



\## Future Improvements



\- User authentication and authorization.

\- Support for additional document formats.

\- Improved document processing and OCR support.

\- Streaming AI responses.

\- Enhanced document management and chat experience.



\## Author



Developed as a full-stack AI project using Angular, FastAPI, Google Gemini, MongoDB, and ChromaDB.

