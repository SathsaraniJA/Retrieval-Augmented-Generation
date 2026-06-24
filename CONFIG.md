# Configuration Guide

## Environment Variables

### Backend Configuration (`backend/.env`)

```ini
# API Configuration
API_TITLE=RAG Chatbot API
API_VERSION=1.0.0
API_HOST=0.0.0.0
API_PORT=8000

# Ollama LLM Configuration
OLLAMA_BASE_URL=http://localhost:11434
DEFAULT_MODEL=llama3

# Embeddings Model
EMBEDDINGS_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Vector Database
CHROMA_DB_PATH=./chroma_db

# Chat History Database
SQLITE_DB_PATH=./chat_history.db

# Document Upload Settings
DOCUMENTS_DIR=../documents
MAX_UPLOAD_SIZE_MB=100
ALLOWED_EXTENSIONS=pdf,txt,docx

# RAG Configuration
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K_RETRIEVE=5
```

### Frontend Configuration (`frontend/.env`)

```ini
# API Base URL
VITE_API_URL=http://localhost:8000
```

## Available Ollama Models

### Pull Models
```bash
# Latest/Recommended
ollama pull llama3

# Other options
ollama pull llama2
ollama pull mistral
ollama pull neural-chat
ollama pull orca-mini
ollama pull zephyr
```

### List Available Models
```bash
ollama list
```

## Performance Tuning

### For Better Quality Responses
```ini
CHUNK_SIZE=2000           # Larger context
TOP_K_RETRIEVE=10         # More relevant chunks
TEMPERATURE=0.3           # More deterministic
```

### For Faster Responses
```ini
CHUNK_SIZE=500            # Smaller context
TOP_K_RETRIEVE=3          # Fewer chunks to process
TEMPERATURE=0.7           # Faster inference
DEFAULT_MODEL=llama2      # Smaller model
```

### For Resource-Constrained Environments
```ini
EMBEDDINGS_MODEL=sentence-transformers/all-MiniLM-L6-v2
DEFAULT_MODEL=neural-chat  # Lightweight model
CHUNK_SIZE=500
TOP_K_RETRIEVE=3
```

## Model Configuration in UI

### Temperature Parameter
- **0.0** - Deterministic, always same output
- **0.3-0.5** - Factual, question-answering
- **0.7** - Balanced
- **0.9-1.0** - Creative, diverse outputs

### Top-K Parameter
- **3-5** - Quick retrieval, focused context
- **10** - Default, good balance
- **20+** - Comprehensive search

### Available Models (must be pulled first)
- `llama3` - Latest, most capable
- `llama2` - Previous version, fast
- `mistral` - Good quality, fast
- `neural-chat` - Lightweight, good for chatting
- `orca-mini` - Very lightweight
- `zephyr` - Specialized for instructions

## Database Configuration

### SQLite Chat History
Located at: `./chat_history.db`

**Tables:**
- `chat_history` - Stores all conversations
- Index on `timestamp` for fast retrieval

**Backup:**
```bash
# Backup chat history
cp chat_history.db chat_history_backup.db
```

### ChromaDB Vector Store
Located at: `./chroma_db/`

**Clearing embeddings:**
- Via API: `DELETE /api/documents/clear`
- Manual: Delete the `chroma_db` folder

## Logging Configuration

### View Backend Logs
```bash
# Already printed to console during development
# For file logging, modify backend/main.py:
import logging
logging.basicConfig(filename='app.log', level=logging.INFO)
```

### Frontend Console
Open browser DevTools (F12) to see frontend logs

## Advanced Configuration

### CORS Settings
In `backend/main.py`, modify:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Specific frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### File Upload Limits
In `config.py`:
```python
max_upload_size_mb: int = 100  # Change max file size
allowed_extensions: list = ["pdf", "txt", "docx"]  # Add more types
```

### Text Chunking Strategy
In `backend/services/rag_service.py`, adjust:
```python
chunk_size=1000        # Tokens per chunk
chunk_overlap=200      # Overlap between chunks
```

## Deployment Configuration

### Production Settings

1. **API Security:**
   ```python
   # Specific CORS origins
   allow_origins=["https://yourdomain.com"]
   ```

2. **Database:**
   - Use PostgreSQL instead of SQLite
   - Implement connection pooling

3. **Authentication:**
   - Add JWT tokens
   - Implement rate limiting

4. **Ollama:**
   - Use GPU acceleration if available
   - Run on separate server for load balancing

5. **Frontend Build:**
   ```bash
   cd frontend
   npm run build
   # Deploy dist/ folder
   ```

---

For more details, see [README.md](README.md) and [QUICKSTART.md](QUICKSTART.md)
