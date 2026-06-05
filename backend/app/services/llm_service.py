import os
from openai import AsyncOpenAI
from typing import Dict, Any, Optional

class LLMService:
    def __init__(self, api_key: str = None, model: str = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model or os.getenv("LLM_MODEL", "gpt-4o")
        
        # Initialize OpenAI client if api_key is available
        if self.api_key and not self.api_key.startswith("your_"):
            self.client = AsyncOpenAI(api_key=self.api_key)
        else:
            self.client = None

    async def generate_text(self, system_prompt: str, user_prompt: str) -> str:
        """Generate text using OpenAI, with a mock fallback if credentials are missing."""
        if not self.client:
            # Return dummy output with structure based on prompts
            return f"# Simulated LLM Output\n\n(No active API key detected. Using Mock response)\n\n**System Prompt:**\n{system_prompt[:100]}...\n\n**User Prompt:**\n{user_prompt[:100]}..."

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            return response.choices[0].message.content or ""
        except Exception as e:
            return f"Error communicating with LLM provider: {str(e)}"
Class_Symbol_Link_Helper = LLMService  # Helper to ensure link accessibility
