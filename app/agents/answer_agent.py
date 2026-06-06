from app.models.schemas import (
    AgentState,
    AnswerResponse
)


def run(state: AgentState):

    if not state.retrieval.documents:

        answer = "No relevant documentation found."

    else:

        answer = state.retrieval.documents[0].content[:500]

    citations = [
        doc.source
        for doc in state.retrieval.documents
    ]

    state.answer = AnswerResponse(
        answer=answer,
        citations=citations
    )

    return state