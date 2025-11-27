# app/services/llm_adapter.py
from typing import List, Dict

class LLMAdapter:
    def generate(self, prompt: str, max_tokens: int=256) -> str:
        raise NotImplementedError
