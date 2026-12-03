"""Optional FastAPI surface for the OPSFORGE GenAI Engineering Lab.

Run: uvicorn api:app --app-dir genai_engineering_lab --reload
All agent endpoints are policy simulations; no external side effects are available.
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from core import retrieve, evaluate_tool_request, request_external_action, estimate_cost

app = FastAPI(title="OPSFORGE GenAI Engineering Lab API", version="0.1.0")
INDEX: list[str] = []

class IndexRequest(BaseModel):
    chunks: list[str] = Field(default_factory=list, max_length=5000)

class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=2000)
    top_k: int = Field(default=5, ge=1, le=20)

class ToolRequest(BaseModel):
    tool_name: str = Field(min_length=1, max_length=80)
    arguments: dict = Field(default_factory=dict)

class ActionRequest(BaseModel):
    action: str = Field(min_length=1, max_length=120)
    approver: str = Field(default="", max_length=120)

class CostRequest(BaseModel):
    input_tokens: int = Field(ge=0, le=100_000_000)
    output_tokens: int = Field(ge=0, le=100_000_000)
    input_price_per_million: float = Field(ge=0, le=100_000)
    output_price_per_million: float = Field(ge=0, le=100_000)

@app.get("/health")
def health():
    return {"status": "ok", "service": "opsforge-genai-lab", "indexed_chunks": len(INDEX)}

@app.post("/index")
def index_documents(request: IndexRequest):
    global INDEX
    INDEX = list(request.chunks)
    return {"indexed_chunks": len(INDEX)}

@app.post("/retrieve")
def search(request: SearchRequest):
    if not INDEX:
        raise HTTPException(status_code=409, detail="Index is empty. POST /index first.")
    return {"results": retrieve(request.query, INDEX, request.top_k)}

@app.post("/agent/tool-check")
def tool_check(request: ToolRequest):
    verdict = evaluate_tool_request(request.tool_name, request.arguments)
    return {"allowed": verdict.allowed, "status": verdict.status, "reasons": verdict.reasons}

@app.post("/agent/external-action")
def external_action(request: ActionRequest):
    verdict = request_external_action(request.action, request.approver)
    return {"allowed": verdict.allowed, "status": verdict.status, "reasons": verdict.reasons,
            "requires_human": verdict.requires_human}

@app.post("/metrics/cost")
def cost(request: CostRequest):
    return {"estimated_cost_usd": estimate_cost(request.input_tokens, request.output_tokens,
            request.input_price_per_million, request.output_price_per_million)}
