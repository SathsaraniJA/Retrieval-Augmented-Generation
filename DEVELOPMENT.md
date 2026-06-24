# Development Guide

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        Frontend (React + Vite)                   │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  ChatWindow (Display) │ InputArea (Controls & Upload)      │  │
│  └────────────────────────────────────────────────────────────┘  │
└─────────────────────────────┬──────────────────────────────────┘
                              │ HTTP/REST
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                   Backend (FastAPI + Uvicorn)                    │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  API Routers                                               │  │
│  │  ├── /api/chat (Chat endpoints)                           │  │
│  │  ├── /api/documents (Upload endpoints)                    │  │
│  │  └── /health (Health checks)                              │  │
│  └────────────────────────────────────────────────────────────┘  │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  Services Layer                                            │  │
│  │  ├── RAGService (ChromaDB + Embeddings)                   │  │
│  │  ├── LLMService (Ollama Integration)                      │  │
│  │  └── ChatHistoryService (SQLite)                          │  │
│  └────────────────────────────────────────────────────────────┘  │
└─────────────┬───────────────────────────────┬────────────────────┘
              │                               │
              ▼                               ▼
    ┌──────────────────────┐        ┌──────────────────────┐
    │  External Services   │        │   Data Stores        │
    ├──────────────────────┤        ├──────────────────────┤
    │  Ollama (LLM)        │        │  ChromaDB (Vectors)  │
    │  HF Embeddings       │        │  SQLite (History)    │
    │  Document Files      │        │  Filesystem (Docs)   │
    └──────────────────────┘        └──────────────────────┘
```

## Frontend Architecture

### Components
- **App.jsx**: Main component, state management
- **ChatWindow.jsx**: Display messages
- **InputArea.jsx**: User input and settings

### Key Features
- Axios for API calls
- React Hooks for state management
- CSS for responsive design

### Extending Frontend
```jsx
// Add new component
// frontend/src/components/MyComponent.jsx
import './MyComponent.css'

function MyComponent() {
  return <div>My Component</div>
}

export default MyComponent
```

## Backend Architecture

### API Layer (`api/`)
- `chat.py` - Chat endpoints
- `documents.py` - Document management
- `health.py` - Health checks

### Services Layer (`services/`)
- `rag_service.py` - RAG operations
- `llm_service.py` - LLM integration
- `chat_history_service.py` - Chat storage

### Utilities (`utils/`)
- `text_processor.py` - Text operations

### Extending Backend

#### Add New API Endpoint
```python
# backend/api/myendpoint.py
from fastapi import APIRouter

router = APIRouter(prefix="/api/myendpoint")

@router.get("/")
async def my_endpoint():
    """My new endpoint"""
    return {"message": "Hello"}

# In backend/main.py
from api import myendpoint
app.include_router(myendpoint.router, tags=["My Endpoint"])
```

#### Add New Service
```python
# backend/services/my_service.py
class MyService:
    def __init__(self):
        print("✅ My Service initialized")
    
    async def my_method(self):
        return "Result"

# Use in API:
from services.my_service import MyService
service = MyService()
```

## Development Workflow

### 1. Feature Development
```bash
# Backend: Modify services/api files
# Frontend: Modify components and styles
# Changes auto-reload in dev mode
```

### 2. Testing API
```bash
# Visit http://localhost:8000/docs
# Use Swagger UI to test endpoints
```

### 3. Testing Frontend
```bash
# Open http://localhost:5173
# Check browser console (F12) for errors
```

### 4. Running Tests (Add if needed)
```bash
# Backend unit tests
pytest backend/

# Frontend tests
npm test --prefix frontend
```

## Common Development Tasks

### Add Support for New File Type

1. **Update config.py:**
```python
allowed_extensions: list = ["pdf", "txt", "docx", "md"]  # Add "md"
```

2. **Update rag_service.py:**
```python
elif file_ext == "md":
    text = await self._extract_md_text(str(file_path))

@staticmethod
async def _extract_md_text(file_path: str) -> str:
    """Extract text from Markdown file"""
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()
```

### Add New LLM Model Parameter

1. **Update API model (chat.py):**
```python
class ChatRequest(BaseModel):
    message: str
    model: Optional[str] = settings.default_model
    temperature: Optional[float] = 0.7
    top_p: Optional[float] = 0.9  # Add this
```

2. **Update LLM service:**
```python
async def generate(self, ..., top_p: float = 0.9):
    payload = {
        ...
        "top_p": top_p,  # Add to request
    }
```

### Add Frontend UI Feature

1. **Create component:**
```jsx
// frontend/src/components/MyFeature.jsx
function MyFeature() {
  return <div>Feature</div>
}
export default MyFeature
```

2. **Add to App.jsx:**
```jsx
import MyFeature from './components/MyFeature'

function App() {
  return (
    <>
      <MyFeature />
      {/* Other components */}
    </>
  )
}
```

## Code Style & Best Practices

### Backend (Python)
```python
# Use async/await
async def my_function():
    pass

# Type hints
def process_text(text: str) -> List[str]:
    pass

# Error handling
try:
    # code
except Exception as e:
    print(f"❌ Error: {str(e)}")
    raise
```

### Frontend (React)
```jsx
// Use functional components
function MyComponent() {
  // Use hooks
  const [state, setState] = useState('')
  
  // Use effect for side effects
  useEffect(() => {
    // cleanup
    return () => {}
  }, [dependencies])
  
  return <div>JSX</div>
}
```

## Debugging

### Backend Debugging
```python
# Add print statements
print(f"Debug: {variable}")

# Use Python debugger
import pdb
pdb.set_trace()

# View logs
# Check main.py console output
```

### Frontend Debugging
```javascript
// Browser console
console.log('Debug:', variable)

// Browser DevTools (F12)
// - Sources tab for breakpoints
// - Console for errors
// - Network tab for API calls
```

## Performance Optimization

### RAG Optimization
```python
# Reduce chunk size for faster retrieval
CHUNK_SIZE=500
TOP_K_RETRIEVE=3

# Use lighter embedding model
EMBEDDINGS_MODEL="sentence-transformers/all-MiniLM-L6-v2"
```

### LLM Optimization
```python
# Use faster model
DEFAULT_MODEL=mistral  # Faster than llama3

# Reduce context window
# Modify prompt in llm_service.py
```

### Frontend Optimization
```javascript
// Use code splitting
import { lazy, Suspense } from 'react'

const ChatWindow = lazy(() => import('./ChatWindow'))

// In component:
<Suspense fallback={<div>Loading...</div>}>
  <ChatWindow />
</Suspense>
```

## Database Migrations

### Update Chat History Schema
```python
# In backend/main.py on startup
ALTER TABLE chat_history ADD COLUMN new_field TEXT
```

### Backup Data
```bash
# Backup chat history
cp chat_history.db chat_history_$(date +%s).db

# Backup embeddings
cp -r chroma_db chroma_db_backup_$(date +%s)
```

## Deployment Checklist

- [ ] Update .env for production
- [ ] Set specific CORS origins
- [ ] Implement authentication
- [ ] Add rate limiting
- [ ] Use production database (PostgreSQL)
- [ ] Enable HTTPS
- [ ] Set up monitoring/logging
- [ ] Test all endpoints
- [ ] Load test the system
- [ ] Prepare backup/recovery plan

## Useful Resources

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)
- [ChromaDB Docs](https://docs.trychroma.com/)
- [Ollama Docs](https://github.com/ollama/ollama)
- [Sentence Transformers](https://www.sbert.net/)

---

For questions or contributions, refer to the main [README.md](README.md)
