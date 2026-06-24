"""
API Router - Document management endpoints
Handles uploading, processing, and managing documents for RAG
"""

from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
import aiofiles
from pathlib import Path

from services.rag_service import RAGService
from config import settings

router = APIRouter(prefix="/documents")
rag_service = RAGService()

@router.post("/upload")
async def upload_documents(files: List[UploadFile] = File(...)):
    """
    Upload documents for RAG processing
    Supports: PDF, TXT, DOCX files
    
    Args:
        files: List of uploaded files
        
    Returns:
        Upload status and processed document count
    """
    try:
        uploaded_count = 0
        errors = []
        
        # Ensure documents directory exists
        Path(settings.documents_dir).mkdir(parents=True, exist_ok=True)
        
        for file in files:
            try:
                # Validate file extension
                file_ext = file.filename.split('.')[-1].lower()
                if file_ext not in settings.allowed_extensions:
                    errors.append(f"{file.filename}: Unsupported file type")
                    continue
                
                # Save file
                file_path = Path(settings.documents_dir) / file.filename
                contents = await file.read()
                
                async with aiofiles.open(file_path, 'wb') as f:
                    await f.write(contents)
                
                # Process and add to RAG
                await rag_service.add_document(str(file_path))
                uploaded_count += 1
                
            except Exception as e:
                errors.append(f"{file.filename}: {str(e)}")
        
        return {
            "uploadedCount": uploaded_count,
            "totalFiles": len(files),
            "errors": errors,
            "message": f"Successfully uploaded {uploaded_count} document(s)"
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/status")
async def document_status():
    """Get status of stored documents and embeddings"""
    try:
        documents_dir = Path(settings.documents_dir)
        doc_files = list(documents_dir.glob('*')) if documents_dir.exists() else []
        
        # Get collection statistics from ChromaDB
        collection_stats = await rag_service.get_collection_stats()
        
        return {
            "documentsCount": len(doc_files),
            "documentsDir": settings.documents_dir,
            "embeddingsCount": collection_stats.get("count", 0),
            "models": {
                "embedding": settings.embeddings_model,
                "llm": settings.default_model
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/clear")
async def clear_documents():
    """Clear all documents and embeddings (use with caution)"""
    try:
        await rag_service.clear_collection()
        
        # Clear documents directory
        documents_dir = Path(settings.documents_dir)
        if documents_dir.exists():
            for file in documents_dir.glob('*'):
                file.unlink()
        
        return {
            "message": "All documents and embeddings cleared",
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
