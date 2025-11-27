# app/services/faiss_adapter.py
import faiss
import numpy as np
from vector_db_adapter import VectorDBAdapter

class FAISSAdapter(VectorDBAdapter):
    def __init__(self, dim):
        self.dim = dim
        self.index = faiss.IndexFlatIP(dim)  # or IndexFlatL2
        self.id_to_meta = {}  # simple metadata store
        self.next_id = 0

    def upsert(self, ids, embeddings, metadatas):
        arr = np.array(embeddings).astype('float32')
        self.index.add(arr)
        for i, mid in enumerate(metadatas):
            self.id_to_meta[self.next_id + i] = mid
        self.next_id += len(embeddings)

    def search(self, query_embedding, top_k=5):
        q = np.array([query_embedding]).astype('float32')
        D, I = self.index.search(q, top_k)
        results = []
        for score, idx in zip(D[0], I[0]):
            meta = self.id_to_meta.get(idx, {})
            results.append({'score': float(score), 'metadata': meta})
        return results
