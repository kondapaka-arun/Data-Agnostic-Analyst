# app/services/pinecone_adapter.py
import pinecone
from vector_db_adapter import VectorDBAdapter

class PineconeAdapter(VectorDBAdapter):
    def __init__(self, index_name, api_key, environment):
        pinecone.init(api_key=api_key, environment=environment)
        self.index = pinecone.Index(index_name)

    def upsert(self, ids, embeddings, metadatas):
        items = [(ids[i], embeddings[i], metadatas[i]) for i in range(len(ids))]
        self.index.upsert(items)

    def search(self, query_embedding, top_k=5):
        resp = self.index.query(vector=query_embedding, top_k=top_k, include_metadata=True)
        return [{'score': x['score'], 'metadata': x['metadata']} for x in resp['matches']]
