# app/services/insight_generator.py
class InsightGenerator:
    def __init__(self, llm_adapter, vector_db, embedding_service):
        self.llm = llm_adapter
        self.vdb = vector_db
        self.embed = embedding_service

    def answer_query(self, query: str, top_k=5):
        q_emb = self.embed.embed([query])[0]
        results = self.vdb.search(q_emb, top_k=top_k)
        context = "\n\n".join([r['metadata'].get('text','')[:1000] for r in results])
        prompt = f"Use the context below to answer the question.\n\nContext:\n{context}\n\nQuestion: {query}\nAnswer concisely:"
        return self.llm.generate(prompt)
