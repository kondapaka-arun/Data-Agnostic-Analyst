# app/loaders/csv_loader.py
import pandas as pd
from base_loader import BaseLoader
from typing import List, Dict

class CSVLoader(BaseLoader):
    def __init__(self, text_columns=None):
        self.text_columns = text_columns

    def load(self, path: str) -> List[Dict]:
        df = pd.read_csv(path)
        text_cols = self.text_columns or df.columns.tolist()
        docs = []
        for i, row in df.iterrows():
            txt = " ".join([str(row[c]) for c in text_cols if pd.notna(row[c])])
            docs.append({"text": txt, "metadata": {"source": path, "row": int(i)}})
        return docs
