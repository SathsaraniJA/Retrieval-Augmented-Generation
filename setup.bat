@echo off
REM RAG Chatbot Setup Script for Windows
REM This script sets up both frontend and backend

echo.
echo ========================================
echo RAG Chatbot - Setup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.9+ from https://www.python.org/
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed or not in PATH
    echo Please install Node.js 18+ from https://nodejs.org/
    pause
    exit /b 1
)

echo ✓ Python and Node.js found
echo.

REM Setup Backend
echo ========================================
echo Setting up Backend...
echo ========================================
cd backend

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
pip install -r requirements.txt

REM Copy .env file
if not exist .env (
    echo Creating .env file...
    copy .env.example .env
    echo ✓ .env created (modify as needed)
)

cd ..

REM Setup Frontend
echo.
echo ========================================
echo Setting up Frontend...
echo ========================================
cd frontend

REM Install dependencies
echo Installing npm dependencies...
call npm install

if not exist .env (
    echo Creating .env file...
    type .env > nul 2>&1 || (
        echo VITE_API_URL=http://localhost:8000 > .env
    )
)

cd ..

echo.
echo ========================================
echo ✓ Setup Complete!
echo ========================================
echo.
echo Next steps:
echo.
echo 1. Ensure Ollama is installed and running:
echo    Download from https://ollama.ai/
echo    Run: ollama pull llama3
echo.
echo 2. Start the Backend (in a terminal):
echo    cd backend
echo    venv\Scripts\activate
echo    python main.py
echo.
echo 3. Start the Frontend (in another terminal):
echo    cd frontend
echo    npm run dev
echo.
echo 4. Open http://localhost:5173 in your browser
echo.
pause
