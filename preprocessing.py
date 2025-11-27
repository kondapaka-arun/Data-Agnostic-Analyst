# app/services/preprocessing.py
import re
from typing import List, Dict

class TextPreprocessor:
    def __init__(self, lower=True, remove_extra_whitespace=True):
        self.lower = lower
        self.remove_extra_whitespace = remove_extra_whitespace

    def clean(self, text: str) -> str:
        t = text
        if self.lower:
            t = t.lower()
        # simple cleaning
        t = re.sub(r'\s+', ' ', t)
        return t.strip()

    def process_docs(self, docs: List[Dict]) -> List[Dict]:
        for d in docs:
            d['text'] = self.clean(d['text'])
        return docs
