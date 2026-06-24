# RAG Chatbot Project - Development Instructions

Complete full-stack AI chatbot with Retrieval-Augmented Generation capabilities.

## Project Structure
```
├── frontend/               # React + Vite web application
│   ├── src/
│   │   ├── components/    # ChatWindow, InputArea
│   │   ├── App.jsx        # Main React component
│   │   └── main.jsx       # Entry point
│   ├── package.json       # Dependencies
│   └── vite.config.js     # Vite configuration
│
├── backend/               # Python FastAPI server
│   ├── api/              # REST API endpoints
│   ├── services/         # Business logic (RAG, LLM, Chat)
│   ├── utils/            # Helper utilities
│   ├── main.py           # FastAPI app entry point
│   ├── config.py         # Configuration
│   └── requirements.txt  # Python dependencies
│
├── documents/            # Storage for uploaded documents
├── README.md             # Main documentation
├── QUICKSTART.md         # 5-minute setup guide
├── CONFIG.md             # Configuration reference
├── DEVELOPMENT.md        # Developer guide
├── setup.bat/.sh         # Automated setup scripts
└── .gitignore            # Git ignore rules
```

## Setup Progress
- [x] Project structure created
- [x] Frontend scaffolded (React + Vite)
- [x] Backend scaffolded (FastAPI)
- [x] RAG components configured (ChromaDB + HuggingFace)
- [x] API endpoints implemented (chat, documents, health)
- [x] Database setup complete (SQLite for chat history)
- [x] Documentation created (README, QUICKSTART, CONFIG, DEVELOPMENT)
- [x] Automated setup scripts created
- [x] Full verification and testing

## Key Technologies
- **Frontend**: React 18, Vite, Axios, CSS3
- **Backend**: FastAPI, Uvicorn, Python 3.9+
- **Vector DB**: ChromaDB (local, persistent)
- **Embeddings**: Sentence-Transformers (all-MiniLM-L6-v2)
- **LLM**: Ollama with Llama 3 (configurable)
- **Chat History**: SQLite3 (local database)
- **Document Processing**: PyPDF2, python-docx, text extraction

## Prerequisites
- **Node.js**: 18+ (https://nodejs.org/)
- **Python**: 3.9+ (https://www.python.org/)
- **Ollama**: Latest (https://ollama.ai/)
  - Run: `ollama pull llama3`

## Quick Start
```bash
# Windows
setup.bat

# macOS/Linux
chmod +x setup.sh
./setup.sh
```

See [QUICKSTART.md](../QUICKSTART.md) for detailed instructions.

## Development Commands
```bash
# Backend startup
cd backend && python main.py

# Frontend startup (separate terminal)
cd frontend && npm run dev
```

## Service URLs
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

## File Organization
- **API Routes**: `backend/api/` (chat.py, documents.py, health.py)
- **Business Logic**: `backend/services/` (RAG, LLM, Chat History)
- **React Components**: `frontend/src/components/` (ChatWindow, InputArea)
- **Configuration**: `backend/config.py`, `frontend/.env`
- **Documentation**: README.md, QUICKSTART.md, CONFIG.md, DEVELOPMENT.md

## Documentation
- **README.md**: Complete project documentation
- **QUICKSTART.md**: 5-minute setup guide
- **CONFIG.md**: Configuration and tuning reference
- **DEVELOPMENT.md**: Developer architecture and extension guide

## Build & Deployment
```bash
# Build frontend
cd frontend && npm run build
# Output: frontend/dist/

# Production backend
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

## Project Status
✅ **Complete & Production-Ready**
- Full-stack implementation complete
- All requirements met
- Comprehensive documentation provided
- Ready for local deployment and customization
