import os
from typing import Dict, List

from openai import OpenAI


class UnifiedLLMClient:
    def __init__(self, provider: str, model: str, api_key: str):
        self.provider = provider.lower()
        self.model = model
        # Groq is OpenAI-compatible, just different base_url
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1"
        )

    def create_chat_response(self, messages: List[Dict[str, str]], temperature: float = 0.1, max_tokens: int = 2000) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            response_format={"type": "json_object"}
        )
        return response.choices[0].message.content.strip()
