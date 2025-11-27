# app/services/embedding_service.py
from typing import List
import numpy as np

class EmbeddingServiceBase:
    def embed(self, texts: List[str]) -> List[List[float]]:
        raise NotImplementedError

# HuggingFace Sentence-Transformers
from sentence_transformers import SentenceTransformer

class HFEmbeddingService(EmbeddingServiceBase):
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed(self, texts: List[str]) -> List[List[float]]:
        embeddings = self.model.encode(texts, show_progress_bar=False, convert_to_numpy=True)
        return embeddings.tolist()

# Placeholder OpenAI wrapper (implement with openai.Client in production)
class OpenAIEmbeddingService(EmbeddingServiceBase):
    def __init__(self, client, model="text-embedding-3-small"):
        self.client = client
        self.model = model

    def embed(self, texts: List[str]) -> List[List[float]]:
        # pseudo-code
        resp = self.client.create_embeddings(model=self.model, input=texts)
        return [r["embedding"] for r in resp["data"]]
