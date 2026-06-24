# Quick Start Guide - RAG Chatbot

## 🚀 5-Minute Setup

### Prerequisites
- Python 3.9+
- Node.js 18+
- Ollama (https://ollama.ai/)

### Step 1: Install Ollama & Pull Model
```bash
# Install Ollama from https://ollama.ai/

# Pull Llama 3 model (first time only, takes a few minutes)
ollama pull llama3

# Verify it's running
curl http://localhost:11434/api/tags
```

### Step 2: Automated Setup (Windows/Mac/Linux)

**Windows:**
```bash
# Open Command Prompt in the project directory
setup.bat
```

**macOS/Linux:**
```bash
# Open Terminal in the project directory
chmod +x setup.sh
./setup.sh
```

### Step 3: Start Services

**Terminal 1 - Backend:**
```bash
cd backend
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### Step 4: Use the Application
Open http://localhost:5173 in your browser

## 📚 Manual Setup (If Automated Setup Fails)

### Backend Setup
```bash
cd backend
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
python main.py
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## 🔍 Verify Everything Works

### Backend Health Check
```bash
curl http://localhost:8000/health
```

### API Documentation
Open http://localhost:8000/docs

### Frontend
Open http://localhost:5173

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Ollama connection failed" | Ensure Ollama is running: `ollama serve` |
| "Model not found" | Pull the model: `ollama pull llama3` |
| "Port 8000 in use" | Kill the process or use different port |
| "Port 5173 in use" | Kill the process or let Vite use next port |
| "ModuleNotFoundError" | Activate venv and reinstall: `pip install -r requirements.txt` |

## 📖 Next Steps

1. Upload some documents (PDF, TXT, DOCX)
2. Ask questions about the content
3. Adjust settings (temperature, model, top-k)
4. Check chat history via API: `http://localhost:8000/docs`

## 💡 Tips

- First API call may be slow (LLM loading)
- Larger documents = Better answers
- Lower temperature (0.3-0.5) for factual responses
- Higher temperature (0.7-0.9) for creative responses

---

For detailed documentation, see [README.md](README.md)
