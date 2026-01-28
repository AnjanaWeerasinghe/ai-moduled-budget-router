"""
API Gateway - FastAPI entry point.
Run: uvicorn app.main:app --reload
"""
from fastapi import FastAPI
from pydantic import BaseModel
from app.router import route_request
from app.budget import budget_manager

app = FastAPI(title="AI Cost-Aware Router")


class ChatRequest(BaseModel):
    prompt: str


@app.post("/chat")
def chat(request: ChatRequest):
    """Route prompt to optimal model based on difficulty and budget."""
    return route_request(request.prompt)


@app.get("/budget")
def get_budget():
    """Get current budget status."""
    return {
        "daily_budget": budget_manager.daily_budget,
        "spent": round(budget_manager.spent, 2),
        "remaining": round(budget_manager.remaining(), 2)
    }


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok"}
