"""
Environment configuration
"""

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings"""
    
    # API Configuration
    api_title: str = "RAG Chatbot API"
    api_version: str = "1.0.0"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    # LLM Configuration
    ollama_base_url: str = "http://localhost:11434"
    default_model: str = "llama3"
    
    # Embeddings Configuration
    embeddings_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # ChromaDB Configuration
    chroma_db_path: str = "./chroma_db"
    
    # Database Configuration
    sqlite_db_path: str = "./chat_history.db"
    
    # File Upload Configuration
    documents_dir: str = "./documents"
    max_upload_size_mb: int = 100
    allowed_extensions: list = ["pdf", "txt", "docx"]
    
    # RAG Configuration
    chunk_size: int = 1000
    chunk_overlap: int = 200
    top_k_retrieve: int = 5
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
