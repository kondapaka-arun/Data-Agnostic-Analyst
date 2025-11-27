# app/loaders/base_loader.py
from abc import ABC, abstractmethod
from typing import List, Dict

class BaseLoader(ABC):
    @abstractmethod
    def load(self, path: str) -> List[Dict]:
        """
        Return list of documents: [{ 'text': str, 'metadata': {...} }, ...]
        """
        pass
