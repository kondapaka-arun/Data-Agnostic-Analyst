# app/services/summarizer.py
from typing import List

class Summarizer:
    def __init__(self, llm_adapter):
        self.llm = llm_adapter

    def summarize(self, texts: List[str], method='llm'):
        joined = "\n\n".join(texts)
        prompt = f"Summarize the following content in 5 bullet points:\n\n{joined}"
        return self.llm.generate(prompt)
