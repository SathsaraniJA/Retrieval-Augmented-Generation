"""
LLM Service
Handles communication with Ollama for generating responses
"""

import aiohttp
from typing import Optional
import asyncio

from config import settings

class LLMService:
    """Service for LLM interactions via Ollama"""
    
    def __init__(self):
        """Initialize LLM service"""
        self.base_url = settings.ollama_base_url
        print(f"✅ LLM Service initialized")
        print(f"   - Ollama Base URL: {self.base_url}")
        print(f"   - Default Model: {settings.default_model}")
    
    async def generate(
        self,
        prompt: str,
        context: Optional[str] = None,
        model: str = settings.default_model,
        temperature: float = 0.7,
        max_tokens: int = 512
    ) -> str:
        """
        Generate response from LLM
        
        Args:
            prompt: User's question/prompt
            context: Retrieved context from RAG
            model: LLM model to use
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum tokens in response
            
        Returns:
            Generated response
        """
        try:
            # Build system prompt with context
            system_prompt = self._build_system_prompt(context)
            
            # Prepare request to Ollama
            payload = {
                "model": model,
                "prompt": prompt,
                "system": system_prompt,
                "temperature": temperature,
                "stream": False,
                "options": {
                    "top_k": 40,
                    "top_p": 0.9,
                }
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.base_url}/api/generate",
                    json=payload,
                    timeout=aiohttp.ClientTimeout(total=300)
                ) as response:
                    if response.status != 200:
                        raise Exception(f"Ollama API error: {response.status}")
                    
                    data = await response.json()
                    return data.get("response", "").strip()
        
        except asyncio.TimeoutError:
            return "I'm thinking... The model took too long to respond. Please try again."
        except aiohttp.ClientConnectorError:
            return "⚠️ Cannot connect to Ollama. Ensure Ollama is running at " + self.base_url
        except Exception as e:
            print(f"❌ LLM Generation Error: {str(e)}")
            return f"Error generating response: {str(e)}"
    
    def _build_system_prompt(self, context: Optional[str] = None) -> str:
        """
        Build system prompt for the LLM
        
        Args:
            context: Retrieved document context
            
        Returns:
            System prompt string
        """
        base_prompt = """You are a helpful AI assistant with access to retrieved documents. 
Answer questions based on the provided context. If the context doesn't contain the answer, 
say "I don't have information about this in the provided documents" rather than making up information.
Be concise and accurate in your responses."""
        
        if context:
            return f"""{base_prompt}

CONTEXT FROM DOCUMENTS:
{context}

---
Based on the above context, please answer the user's question."""
        
        return base_prompt
    
    async def list_available_models(self) -> list:
        """
        List available models in Ollama
        
        Returns:
            List of available model names
        """
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"{self.base_url}/api/tags",
                    timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        models = [model["name"] for model in data.get("models", [])]
                        return models
                    return []
        except Exception as e:
            print(f"⚠️ Error listing models: {str(e)}")
            return []
