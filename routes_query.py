# app/api/routes_query.py
from fastapi import APIRouter
from pydantic import BaseModel


router = APIRouter()

class QueryRequest(BaseModel):
    query: str

@router.post("/query")
def query(req: QueryRequest):
    import insight_generator #import InsightGenerator
    # assume DI
    answer = insight_generator.answer_query(req.query)
    return {"answer": answer}
