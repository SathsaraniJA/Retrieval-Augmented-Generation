"""
RAG Service
Handles document processing, embeddings, and retrieval using ChromaDB
"""

import os
import asyncio
from pathlib import Path
from typing import List, Dict, Optional

import chromadb
from sentence_transformers import SentenceTransformer
import PyPDF2
from docx import Document

from config import settings
from utils.text_processor import TextProcessor

class RAGService:
    """Service for managing RAG operations"""
    
    def __init__(self):
        """Initialize RAG service with ChromaDB and embeddings model"""
        # Initialize ChromaDB
        self.db_path = settings.chroma_db_path
        Path(self.db_path).mkdir(parents=True, exist_ok=True)
        
        self.client = chromadb.PersistentClient(path=self.db_path)
        self.collection = self.client.get_or_create_collection(
            name="documents",
            metadata={"hnsw:space": "cosine"}
        )
        
        # Initialize embeddings model
        self.embeddings_model = SentenceTransformer(settings.embeddings_model)
        
        # Initialize text processor
        self.text_processor = TextProcessor()
        
        print(f"✅ RAG Service initialized")
        print(f"   - Embeddings Model: {settings.embeddings_model}")
        print(f"   - ChromaDB Path: {self.db_path}")
    
    async def add_document(self, file_path: str) -> Dict:
        """
        Process and add document to RAG system
        
        Args:
            file_path: Path to the document file
            
        Returns:
            Processing status and statistics
        """
        try:
            file_path = Path(file_path)
            
            if not file_path.exists():
                raise FileNotFoundError(f"File not found: {file_path}")
            
            file_ext = file_path.suffix.lower()[1:]  # Remove leading dot
            
            # Extract text based on file type
            if file_ext == "pdf":
                text = await self._extract_pdf_text(str(file_path))
            elif file_ext == "txt":
                text = await self._extract_txt_text(str(file_path))
            elif file_ext == "docx":
                text = await self._extract_docx_text(str(file_path))
            else:
                raise ValueError(f"Unsupported file type: {file_ext}")
            
            if not text or len(text.strip()) == 0:
                raise ValueError("No text content extracted from file")
            
            # Split text into chunks
            chunks = self.text_processor.chunk_text(
                text,
                chunk_size=settings.chunk_size,
                chunk_overlap=settings.chunk_overlap
            )
            
            # Generate embeddings and add to collection
            document_name = file_path.stem
            
            for i, chunk in enumerate(chunks):
                embedding = self.embeddings_model.encode(chunk).tolist()
                
                self.collection.add(
                    ids=[f"{document_name}_{i}"],
                    embeddings=[embedding],
                    metadatas=[{
                        "source": document_name,
                        "chunk": i,
                        "file_type": file_ext
                    }],
                    documents=[chunk]
                )
            
            return {
                "status": "success",
                "document": document_name,
                "chunks_created": len(chunks),
                "total_tokens": len(text.split())
            }
            
        except Exception as e:
            print(f"❌ Error processing document: {str(e)}")
            raise
    
    async def query(self, query: str, top_k: int = 5) -> List[Dict]:
        """
        Query documents using RAG
        
        Args:
            query: User query
            top_k: Number of top results to return
            
        Returns:
            List of relevant documents
        """
        try:
            # Generate query embedding
            query_embedding = self.embeddings_model.encode(query).tolist()
            
            # Query ChromaDB collection
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k,
                include=["documents", "metadatas", "distances"]
            )
            
            # Format results
            formatted_results = []
            if results["documents"]:
                for i, (doc, metadata, distance) in enumerate(
                    zip(results["documents"][0], results["metadatas"][0], results["distances"][0])
                ):
                    formatted_results.append({
                        "rank": i + 1,
                        "content": doc,
                        "source": metadata.get("source", "Unknown"),
                        "relevance_score": 1 - distance  # Convert distance to relevance
                    })
            
            return formatted_results
            
        except Exception as e:
            print(f"❌ Error querying documents: {str(e)}")
            return []
    
    async def get_collection_stats(self) -> Dict:
        """Get statistics about the document collection"""
        try:
            count = self.collection.count()
            return {
                "count": count,
                "collection_name": "documents"
            }
        except Exception as e:
            print(f"⚠️ Error getting collection stats: {str(e)}")
            return {"count": 0}
    
    async def clear_collection(self) -> None:
        """Clear all documents from collection"""
        try:
            self.client.delete_collection(name="documents")
            self.collection = self.client.get_or_create_collection(
                name="documents",
                metadata={"hnsw:space": "cosine"}
            )
            print("✅ Collection cleared")
        except Exception as e:
            print(f"❌ Error clearing collection: {str(e)}")
            raise
    
    @staticmethod
    async def _extract_pdf_text(file_path: str) -> str:
        """Extract text from PDF file"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
        except Exception as e:
            print(f"⚠️ Error extracting PDF text: {str(e)}")
        return text
    
    @staticmethod
    async def _extract_txt_text(file_path: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            print(f"⚠️ Error reading TXT file: {str(e)}")
            return ""
    
    @staticmethod
    async def _extract_docx_text(file_path: str) -> str:
        """Extract text from DOCX file"""
        text = ""
        try:
            doc = Document(file_path)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        except Exception as e:
            print(f"⚠️ Error extracting DOCX text: {str(e)}")
        return text
