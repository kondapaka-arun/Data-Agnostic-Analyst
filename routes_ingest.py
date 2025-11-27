# app/api/routes_ingest.py
from fastapi import APIRouter, UploadFile, File
from ingestion import IngestionService
#import IngestionService

router = APIRouter()

@router.post("/ingest")
async def ingest(file: UploadFile = File(...)):
    # save temporary, detect type, run ingestion
    contents = await file.read()
    path = f"/tmp/{file.filename}"
    open(path, "wb").write(contents)
    result = IngestionService.ingest_file(path)
    return {"status": "ok", "ingested": result}
