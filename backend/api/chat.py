"""
API Router - Chat endpoints
Handles user messages and RAG-based responses
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from services.rag_service import RAGService
from services.llm_service import LLMService
from services.chat_history_service import ChatHistoryService
from config import settings

router = APIRouter(prefix="/chat")
rag_service = RAGService()
llm_service = LLMService()
chat_history_service = ChatHistoryService()

class ChatRequest(BaseModel):
    """Chat request model"""
    message: str
    model: Optional[str] = settings.default_model
    temperature: Optional[float] = 0.7
    top_k: Optional[int] = settings.top_k_retrieve

class ChatResponse(BaseModel):
    """Chat response model"""
    response: str
    context: Optional[str] = None
    model: str
    sources: Optional[list] = None

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a message and get RAG-based response
    
    Args:
        request: Chat request with message and optional model config
        
    Returns:
        ChatResponse with bot response and relevant context
    """
    try:
        # Validate message
        if not request.message or len(request.message.strip()) == 0:
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        # Retrieve relevant documents
        search_results = await rag_service.query(
            query=request.message,
            top_k=request.top_k
        )
        
        # Build context from retrieved documents
        context = "\n".join([doc.get("content", "") for doc in search_results])
        
        # Generate response using LLM
        response = await llm_service.generate(
            prompt=request.message,
            context=context,
            model=request.model,
            temperature=request.temperature
        )
        
        # Save to chat history
        await chat_history_service.save_message(
            user_message=request.message,
            bot_response=response,
            model=request.model,
            context=context
        )
        
        return ChatResponse(
            response=response,
            context=context[:200] if context else None,
            model=request.model,
            sources=[doc.get("source", "") for doc in search_results]
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

@router.get("/history")
async def get_chat_history(limit: int = 50):
    """
    Get chat history
    
    Args:
        limit: Number of recent messages to retrieve
        
    Returns:
        List of chat messages
    """
    try:
        history = await chat_history_service.get_messages(limit=limit)
        return {
            "count": len(history),
            "messages": history
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/history")
async def clear_chat_history():
    """Clear all chat history"""
    try:
        await chat_history_service.clear()
        return {
            "message": "Chat history cleared",
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
