import time
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any

from app.core.logger import logger
from app.services.rag_service import index_documents, semantic_search
from app.internal.bedrock_mock import invoke_llm_mock, evaluate_response

app = FastAPI(title="EVA Agent API", version="1.0.0")

class AskRequest(BaseModel):
    query: str

class AskResponse(BaseModel):
    answer: str
    sources: List[str]
    evaluation: Dict[str, Any]

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "EVA Agent"}

@app.post("/documents/index")
def index_docs():
    start_time = time.time()
    try:
        chunks_indexed = index_documents()
        logger.info("Indexação concluída", extra={"extra_data": {"chunks": chunks_indexed}})
        return {"message": "Documentos indexados com sucesso", "chunks_indexed": chunks_indexed}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/assistant/ask", response_model=AskResponse)
def ask_assistant(request: AskRequest):
    start_time = time.time()
    
    # 1. Recuperação (Retrieval)
    context = semantic_search(request.query)
    
    # 2. Geração (Generation)
    answer = invoke_llm_mock(request.query, context)
    
    # 3. Avaliação
    evaluation = evaluate_response(request.query, answer, context)
    
    latency = round(time.time() - start_time, 3)
    
    # 4. Observabilidade (CloudWatch Mock)
    log_data = {
        "query": request.query,
        "latency_sec": latency,
        "sources_used": len(context),
        "evaluation_scores": evaluation
    }
    logger.info("Interação com Assistant", extra={"extra_data": log_data})
    
    return AskResponse(answer=answer, sources=context, evaluation=evaluation)

@app.get("/assistant/logs")
def get_logs():
    """Retorna as últimas 10 linhas de log geradas."""
    try:
        with open("logs/eva_agent.log", "r") as f:
            lines = f.readlines()
            return {"logs": [eval(line) for line in lines[-10:]]}
    except FileNotFoundError:
        return {"logs": []}