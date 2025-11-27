# app/services/chunker.py
from typing import List, Dict
#import tiktoken  # optional tokenizer; or use transformers tokenizers

from tokenizers import Tokenizer

def simple_token_count(text: str) -> int:
    return len(text.split())

class TextChunker:
    def __init__(self, max_tokens=500, overlap=50):
        self.max_tokens = max_tokens
        self.overlap = overlap

    def chunk_text(self, text: str):
        words = text.split()
        i = 0
        chunks = []
        while i < len(words):
            j = min(i + self.max_tokens, len(words))
            chunk = " ".join(words[i:j])
            chunks.append(chunk)
            i = j - self.overlap
            if i < 0:
                i = 0
        return chunks

    def chunk_docs(self, docs: List[Dict]):
        out = []
        for d in docs:
            chunks = self.chunk_text(d['text'])
            for idx, c in enumerate(chunks):
                meta = d.get('metadata', {}).copy()
                meta.update({"chunk_id": idx})
                out.append({"text": c, "metadata": meta})
        return out
