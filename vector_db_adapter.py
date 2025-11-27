# app/services/vector_db_adapter.py
from typing import List, Dict, Any

class VectorDBAdapter:
    def upsert(self, ids: List[str], embeddings: List[List[float]], metadatas: List[Dict]):
        raise NotImplementedError

    def search(self, query_embedding: List[float], top_k: int=5) -> List[Dict]:
        raise NotImplementedError
