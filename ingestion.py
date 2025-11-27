import os
from fastapi import UploadFile

from base_loader import BaseLoader
from csv_loader import CSVLoader
from pdf_loader import PDFLoader
from text_loader import TextLoader
from image_loader import ImageLoader
from preprocessing import TextPreprocessor
from chunker import TextChunker
from embedding_service import EmbeddingServiceBase
from vector_db_adapter import VectorDBAdapter
from insight_generator import InsightGenerator


class IngestionService:

    async def process_uploaded_file(self, file: UploadFile):
        file_ext = file.filename.split(".")[-1].lower()

        loader = self._get_loader(file_ext)

        raw_data = await loader.load_file(file)
        preprocessor = TextPreprocessor()
        cleaned_text = preprocessor.preprocess(raw_data)

        chunker = TextChunker()
        chunks = chunker.chunk_text(cleaned_text)

        embedding_service = EmbeddingServiceBase()
        vectors = embedding_service.embed_chunks(chunks)

        vectordb = VectorDBAdapter()
        vectordb.insert_vectors(vectors)

        insights = InsightGenerator().generate_insights(cleaned_text)

        return {
            "status": "success",
            "chunks": len(chunks),
            "insights": insights[:5]
        }

    # ✅ NEW FUNCTION: ingest_file for file path ingestion
    def ingest_file(self, file_path: str):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"❌ File not found: {file_path}")

        ext = file_path.split(".")[-1].lower()

        loader = self._get_loader(ext)

        # ---- Load raw text depending on loader type ----
        if isinstance(loader, (CSVLoader, TextLoader, PDFLoader, ImageLoader)):
            raw_data = loader.load_from_path(file_path)
        else:
            raise ValueError("❌ Loader does not support path-based loading")

        # ---- Preprocess ----
        preprocessor = TextPreprocessor()
        cleaned_text = preprocessor.preprocess(raw_data)

        # ---- Chunking ----
        chunker = TextChunker()
        chunks = chunker.chunk_text(cleaned_text)

        # ---- Embedding ----
        embedding_service = EmbeddingServiceBase()
        vectors = embedding_service.embed_chunks(chunks)

        # ---- Insert into VectorDB ----
        vectordb = VectorDBAdapter()
        vectordb.insert_vectors(vectors)

        # ---- Insights ----
        insights = InsightGenerator().generate_insights(cleaned_text)

        return {
            "status": "success",
            "file": os.path.basename(file_path),
            "chunks": len(chunks),
            "insights": insights[:5]
        }

    # ------------------------------------------------
    # loader selector
    # ------------------------------------------------
    def _get_loader(self, ext: str) -> BaseLoader:
        if ext == "csv":
            return CSVLoader()
        if ext in ["txt", "log"]:
            return TextLoader()
        if ext == "pdf":
            return PDFLoader()
        if ext in ["jpg", "jpeg", "png"]:
            return ImageLoader()
        raise ValueError(f"Unsupported file type: {ext}")
