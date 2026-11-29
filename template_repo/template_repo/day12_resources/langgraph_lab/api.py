"""FastAPI endpoints for the LangGraph agent service."""

from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from agent_graph import build_graph, resume, start
from llm import ChatModel, OpenAICompatibleChat

app = FastAPI(title="LangGraph agent service")

_graph = None
_pending_threads: set[str] = set()


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


class ApprovalRequest(BaseModel):
    thread_id: str
    approved: bool


def get_model() -> ChatModel:
    """Create the model client from environment configuration."""
    return OpenAICompatibleChat()


def get_graph():
    """Build and cache the graph on first use."""
    global _graph

    if _graph is None:
        _graph = build_graph(get_model())

    return _graph


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest) -> dict:
    thread_id = str(uuid4())

    result = start(
        get_graph(),
        request.question,
        thread_id,
    )

    if result["status"] == "needs_approval":
        _pending_threads.add(thread_id)

    return {"thread_id": thread_id, **result}


@app.post("/approve")
def approve(request: ApprovalRequest) -> dict:
    if request.thread_id not in _pending_threads:
        raise HTTPException(
            status_code=404,
            detail="Unknown or inactive thread ID",
        )

    _pending_threads.remove(request.thread_id)

    result = resume(
        get_graph(),
        request.thread_id,
        request.approved,
    )

    if result["status"] == "needs_approval":
        _pending_threads.add(request.thread_id)

    return {"thread_id": request.thread_id, **result}
