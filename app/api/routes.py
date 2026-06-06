from fastapi import APIRouter
from pathlib import Path


from app.models.schemas import (
    ProcessRequest,
    ProcessResponse,
    AgentState
)

from app.graph.workflow import build_graph

router = APIRouter()

graph = build_graph()

@router.get("/health")
def health():

    return {
        "status": "healthy"
    }

@router.post(
    "/process",
    response_model=ProcessResponse
)
def process_query(
    request: ProcessRequest
):

    state = AgentState(
        query=request.query
    )

    result = graph.invoke(state)

    if result.get("escalation"):

        return ProcessResponse(
            status="escalated",
            escalation=result["escalation"]
        )

    return ProcessResponse(
        status="answered",
        answer=result["answer"].answer,
        citations=result["answer"].citations
    )

ARTICLES_DIR = Path("data/articles")


@router.get("/articles/{article_name}")
def get_article(article_name: str):

    file_path = ARTICLES_DIR / article_name

    if not file_path.exists():

        return {
            "error": "Article not found"
        }

    return {
        "article": file_path.read_text()
    }