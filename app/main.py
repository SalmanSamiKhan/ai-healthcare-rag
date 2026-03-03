from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, List
from app.security import get_api_key
from app.services.embedding import embedding_service
from app.services.vector_store import vector_store
from app.services.generator import generate_response
from app.services.translator import mock_translate
from app.config import settings

app = FastAPI(title="AI Healthcare RAG System", version="0.1.0")

class QueryRequest(BaseModel):
    query: str
    output_language: Optional[str] = None

class RetrieveRequest(BaseModel):
    query: str

@app.post("/ingest")
async def ingest_document(file: UploadFile = File(...), api_key: str = Depends(get_api_key)):
    if not file.filename.endswith(".txt"):
        raise HTTPException(400, "Only .txt files allowed")
    
    content = await file.read()
    text = content.decode("utf-8")
    lang = embedding_service.detect_language(text)
    embedding = embedding_service.generate_embedding(text)
    
    vector_store.add_document(embedding, text, lang)
    
    return {"status": "success", "language_detected": lang, "filename": file.filename}

@app.post("/retrieve")
async def retrieve_documents(request: RetrieveRequest, api_key: str = Depends(get_api_key)):
    lang = embedding_service.detect_language(request.query)
    embedding = embedding_service.generate_embedding(request.query)
    results = vector_store.search(embedding)
    return {"query": request.query, "language": lang, "results": results}

@app.post("/generate")
async def generate_answer(request: QueryRequest, api_key: str = Depends(get_api_key)):
    lang = embedding_service.detect_language(request.query)
    embedding = embedding_service.generate_embedding(request.query)
    context = vector_store.search(embedding)
    
    response_text = generate_response(request.query, context, lang)
    
    if request.output_language and request.output_language != lang:
        response_text = mock_translate(response_text, request.output_language)
        
    return {"response": response_text, "language": request.output_language or lang}