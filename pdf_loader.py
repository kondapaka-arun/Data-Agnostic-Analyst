# app/loaders/pdf_loader.py
import fitz  # PyMuPDF
from base_loader import BaseLoader
from typing import List, Dict

class PDFLoader(BaseLoader):
    def load(self, path: str) -> List[Dict]:
        doc = fitz.open(path)
        docs = []
        for page_no in range(doc.page_count):
            page = doc.load_page(page_no)
            text = page.get_text("text")
            if text.strip():
                docs.append({"text": text, "metadata": {"source": path, "page": page_no}})
        return docs
