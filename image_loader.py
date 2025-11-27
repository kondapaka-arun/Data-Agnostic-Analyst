# app/loaders/image_loader.py
from base_loader import BaseLoader
from typing import List, Dict
import pytesseract
from PIL import Image

class ImageLoader(BaseLoader):
    def load(self, path: str) -> List[Dict]:
        img = Image.open(path)
        text = pytesseract.image_to_string(img)
        return [{"text": text, "metadata": {"source": path}}]
