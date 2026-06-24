"""
API Router - Health check endpoints
"""

from fastapi import APIRouter
from datetime import datetime

router = APIRouter(prefix="/health")

@router.get("/")
async def health_check():
    """Check API health status"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "RAG Chatbot API"
    }

@router.get("/ready")
async def readiness_check():
    """Check if API is ready to serve requests"""
    return {
        "ready": True,
        "timestamp": datetime.now().isoformat()
    }
