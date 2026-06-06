from app.models.schemas import (
    AgentState,
    RetrievalResult,
    RetrievedDocument
)

from app.rag.retriever import retrieve_documents


def run(state: AgentState):

    docs = retrieve_documents(
        state.query
    )

    documents = []

    for doc in docs:

        documents.append(
            RetrievedDocument(
                document_id=doc["source"],
                source=doc["source"],
                content=doc["content"],
                score=doc["score"]
            )
        )

    state.retrieval = RetrievalResult(
        query=state.query,
        documents=documents
    )

    return state