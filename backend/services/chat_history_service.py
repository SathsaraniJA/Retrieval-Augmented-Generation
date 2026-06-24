"""
Chat History Service
Manages chat history storage in SQLite
"""

import sqlite3
from pathlib import Path
from datetime import datetime
from typing import List, Dict
import json

from config import settings

class ChatHistoryService:
    """Service for managing chat history"""
    
    def __init__(self):
        """Initialize chat history service"""
        self.db_path = settings.sqlite_db_path
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self._initialize_db()
        print(f"✅ Chat History Service initialized")
        print(f"   - Database: {self.db_path}")
    
    def _initialize_db(self) -> None:
        """Initialize SQLite database schema"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Create chat history table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_message TEXT NOT NULL,
                    bot_response TEXT NOT NULL,
                    model TEXT NOT NULL,
                    context TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    sources TEXT
                )
            """)
            
            # Create index on timestamp for faster queries
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_timestamp 
                ON chat_history(timestamp DESC)
            """)
            
            conn.commit()
            conn.close()
            print("✅ Database schema initialized")
        except Exception as e:
            print(f"❌ Error initializing database: {str(e)}")
            raise
    
    async def save_message(
        self,
        user_message: str,
        bot_response: str,
        model: str = settings.default_model,
        context: str = "",
        sources: List[str] = None
    ) -> int:
        """
        Save chat message to history
        
        Args:
            user_message: User's message
            bot_response: Bot's response
            model: LLM model used
            context: Retrieved context
            sources: Source documents
            
        Returns:
            Message ID
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            sources_json = json.dumps(sources) if sources else json.dumps([])
            
            cursor.execute("""
                INSERT INTO chat_history 
                (user_message, bot_response, model, context, sources, timestamp)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                user_message,
                bot_response,
                model,
                context[:1000],  # Limit context size
                sources_json,
                datetime.now().isoformat()
            ))
            
            conn.commit()
            message_id = cursor.lastrowid
            conn.close()
            
            return message_id
        except Exception as e:
            print(f"❌ Error saving message: {str(e)}")
            raise
    
    async def get_messages(self, limit: int = 50, offset: int = 0) -> List[Dict]:
        """
        Retrieve chat history
        
        Args:
            limit: Number of messages to retrieve
            offset: Offset for pagination
            
        Returns:
            List of chat messages
        """
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT id, user_message, bot_response, model, context, timestamp, sources
                FROM chat_history
                ORDER BY timestamp DESC
                LIMIT ? OFFSET ?
            """, (limit, offset))
            
            rows = cursor.fetchall()
            conn.close()
            
            messages = []
            for row in rows:
                messages.append({
                    "id": row["id"],
                    "userMessage": row["user_message"],
                    "botResponse": row["bot_response"],
                    "model": row["model"],
                    "context": row["context"],
                    "timestamp": row["timestamp"],
                    "sources": json.loads(row["sources"])
                })
            
            return messages
        except Exception as e:
            print(f"❌ Error retrieving messages: {str(e)}")
            return []
    
    async def clear(self) -> None:
        """Clear all chat history"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM chat_history")
            conn.commit()
            conn.close()
            print("✅ Chat history cleared")
        except Exception as e:
            print(f"❌ Error clearing history: {str(e)}")
            raise
    
    async def get_stats(self) -> Dict:
        """Get chat history statistics"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("SELECT COUNT(*) as total FROM chat_history")
            total = cursor.fetchone()[0]
            
            cursor.execute("""
                SELECT model, COUNT(*) as count
                FROM chat_history
                GROUP BY model
                ORDER BY count DESC
            """)
            
            model_stats = cursor.fetchall()
            conn.close()
            
            return {
                "total_messages": total,
                "model_stats": [
                    {"model": stat[0], "count": stat[1]}
                    for stat in model_stats
                ]
            }
        except Exception as e:
            print(f"❌ Error getting stats: {str(e)}")
            return {"total_messages": 0}
