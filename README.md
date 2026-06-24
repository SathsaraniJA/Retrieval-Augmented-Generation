# RAG Chatbot - Retrieval-Augmented Generation AI Assistant

A full-stack AI chatbot application with Retrieval-Augmented Generation (RAG) capabilities. Upload documents and ask questions about them using local LLMs and vector embeddings.

## 🌟 Features

- **Document Upload Support**: PDF, TXT, and DOCX files
- **RAG Pipeline**: Retrieval-Augmented Generation using ChromaDB
- **Local LLM**: Integration with Ollama (Llama 3, Llama 2, Mistral, etc.)
- **Vector Embeddings**: HuggingFace embeddings (all-MiniLM-L6-v2)
- **Chat History**: SQLite database for persistent chat records
- **Modern UI**: React + Vite with responsive design
- **REST API**: FastAPI backend with comprehensive endpoints
- **Configuration**: Customizable model selection and parameters

## 📋 Prerequisites

- **Node.js**: 18+ ([Download](https://nodejs.org/))
- **Python**: 3.9+ ([Download](https://www.python.org/))
- **Ollama**: Latest version ([Download](https://ollama.ai/))
- **Git**: For version control

### Verify Installations

```bash
# Check Node.js
node --version
npm --version

# Check Python
python --version

# Check Ollama (after installation)
ollama --version
```

## 🚀 Quick Start

### 1. Clone/Extract Project

```bash
cd path/to/Retrieval-Augmented\ Generation
```

### 2. Set Up Ollama

Ollama needs to be running before starting the backend.

#### Windows:
1. Download and install Ollama from https://ollama.ai/
2. Start Ollama (it runs as a service)
3. Pull the Llama 3 model:

```bash
ollama pull llama3
```

4. Verify Ollama is running:
```bash
curl http://localhost:11434/api/tags
```

### 3. Set Up Backend

```bash
cd backend

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env
# Or on macOS/Linux:
cp .env.example .env

# Start the backend server
python main.py
```

The backend will start at `http://localhost:8000`

**API Documentation**: Open http://localhost:8000/docs in your browser

### 4. Set Up Frontend

In a **new terminal**:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

## �️ Complete Start-to-End Process

1. Install prerequisites: Node.js 18+, Python 3.9+, and Ollama.
2. Open a terminal and run Ollama, then pull the default model:

```bash
ollama pull llama3
```

3. Start the backend:

```bash
cd backend
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python main.py
```

4. Start the frontend in a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

5. Open the app in your browser at `http://localhost:5173`.
6. Upload documents and ask questions.
> If you see `Error uploading document: Network Error`, the backend is not reachable. Make sure the backend is running on `http://localhost:8000` and you installed `backend/requirements.txt`.
## 📖 Usage Guide

### 1. Access the Application

1. Open your browser to `http://localhost:5173`
2. You should see the RAG Chatbot interface

### 2. Upload Documents

1. Click the **"📁 Upload"** button
2. Select one or more PDF, TXT, or DOCX files
3. Wait for the upload to complete

### 3. Ask Questions

1. Type your question in the message input box
2. Click **"📤 Send"** or press `Shift+Enter`
3. The chatbot will search your documents and provide an answer

### 4. Configure Model Settings

1. Click the **"⚙️ Settings"** button
2. Change:
   - **LLM Model**: Select different models (requires pulling them via Ollama first)
   - **Temperature**: Controls response randomness (0=deterministic, 1=creative)
   - **Top-K**: Number of document chunks to retrieve

## 🏗️ Project Structure

```
Retrieval-Augmented Generation/
├── frontend/                    # React + Vite web application
│   ├── src/
│   │   ├── components/         # React components (ChatWindow, InputArea)
│   │   ├── App.jsx             # Main React component
│   │   ├── main.jsx            # Entry point
│   │   └── index.css           # Global styles
│   ├── index.html              # HTML template
│   ├── package.json            # Frontend dependencies
│   └── vite.config.js          # Vite configuration
│
├── backend/                     # Python FastAPI server
│   ├── api/
│   │   ├── chat.py             # Chat API endpoints
│   │   ├── documents.py        # Document upload endpoints
│   │   └── health.py           # Health check endpoints
│   ├── services/
│   │   ├── rag_service.py      # RAG operations (ChromaDB, embeddings)
│   │   ├── llm_service.py      # LLM/Ollama integration
│   │   └── chat_history_service.py  # Chat history management
│   ├── utils/
│   │   └── text_processor.py   # Text chunking and processing
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py               # Configuration management
│   ├── requirements.txt        # Python dependencies
│   └── .env.example            # Environment template
│
├── documents/                   # Uploaded documents (created at runtime)
├── .github/
│   └── copilot-instructions.md # Project setup notes
└── README.md                   # This file
```

## 🔌 API Endpoints

### Health Check
- `GET /health` - API health status
- `GET /health/ready` - Readiness status

### Documents
- `POST /api/documents/upload` - Upload documents
- `GET /api/documents/status` - Get document statistics
- `DELETE /api/documents/clear` - Clear all documents

### Chat
- `POST /api/chat` - Send message and get response
- `GET /api/chat/history` - Get chat history
- `DELETE /api/chat/history` - Clear chat history

Interactive API documentation available at: `http://localhost:8000/docs`

## 🔧 Configuration

### Backend Environment Variables

Edit `backend/.env`:

```ini
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434
DEFAULT_MODEL=llama3

# Embeddings
EMBEDDINGS_MODEL=sentence-transformers/all-MiniLM-L6-v2

# RAG
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K_RETRIEVE=5

# Database
SQLITE_DB_PATH=./chat_history.db
CHROMA_DB_PATH=./chroma_db
```

### Available Ollama Models

```bash
# Pull additional models
ollama pull llama2
ollama pull mistral
ollama pull neural-chat

# List installed models
ollama list
```

## 🛠️ Troubleshooting

### "Cannot connect to Ollama"
- Ensure Ollama is installed and running
- Verify Ollama is accessible at http://localhost:11434
- Check firewall settings

### "Model not found"
- Pull the model first: `ollama pull llama3`
- Restart the backend after pulling a new model

### "Port already in use"
- Backend (8000): Kill process or change port in `backend/main.py`
- Frontend (5173): Kill process or Vite will use next available port

### Slow responses
- Reduce `TOP_K_RETRIEVE` in settings
- Decrease `CHUNK_SIZE` for smaller context
- Ensure sufficient system RAM (4GB minimum, 8GB+ recommended)

### Document upload fails
- Ensure file size < 100MB
- Verify file format (PDF, TXT, DOCX)
- Check `documents/` folder permissions
- Confirm the backend is started and reachable at `http://localhost:8000`
- Install backend dependencies with `cd backend && python -m pip install -r requirements.txt`

## 📦 Dependencies

### Frontend
- React 18
- Vite
- Axios
- CSS3

### Backend
- FastAPI
- Uvicorn
- ChromaDB
- Sentence-Transformers
- PyPDF2
- Python-DOCX
- Ollama Python client

## 🧠 How RAG Works

1. **Document Upload**: User uploads PDF/TXT/DOCX files
2. **Text Extraction**: Content is extracted from documents
3. **Chunking**: Text is split into overlapping chunks
4. **Embedding**: Chunks are converted to vector embeddings
5. **Storage**: Embeddings are stored in ChromaDB
6. **Query**: User question is converted to embedding
7. **Retrieval**: Similar document chunks are retrieved
8. **Generation**: LLM generates response using retrieved context

## 📝 Example Workflow

```bash
# Terminal 1: Start Ollama
ollama serve

# Terminal 2: Pull Llama 3
ollama pull llama3

# Terminal 3: Start Backend
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python main.py

# Terminal 4: Start Frontend
cd frontend
npm run dev
```

Then open http://localhost:5173 and start chatting!

## 🚢 Production Deployment

### Considerations
- Set `CORS` origins to specific frontend URL
- Use environment variables for sensitive configs
- Enable HTTPS for frontend and API
- Use production database (PostgreSQL recommended over SQLite)
- Implement authentication/authorization
- Add rate limiting
- Monitor Ollama model performance

### Build Commands
```bash
# Frontend
cd frontend
npm run build
# Output: frontend/dist/

# Backend
# Use ASGI server like Gunicorn:
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest improvements
- Extend functionality
- Optimize performance

## 📄 License

This project is provided as-is for educational and commercial use.

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Ollama Documentation](https://github.com/ollama/ollama)
- [Hugging Face Models](https://huggingface.co/models)
- [React Documentation](https://react.dev/)
- [Vite Documentation](https://vitejs.dev/)

## 💡 Tips & Best Practices

1. **Document Quality**: Better documents = Better answers
2. **Chunk Size**: Balance between context size and relevance
3. **Model Selection**: Smaller models are faster but less capable
4. **Temperature**: Use 0.3-0.5 for factual answers, 0.7-0.9 for creative
5. **Regular Backups**: Backup chat history and vector database

---

**Built with ❤️ using RAG, FastAPI, React, and Ollama**

For issues or questions, ensure all services are running and check the API logs at `http://localhost:8000/docs`
