import uuid

from app.models.schemas import (
    AgentState,
    EscalationPackage
)


def run(state: AgentState):

    ticket_id = str(uuid.uuid4())[:8]

    state.escalation = EscalationPackage(
        ticket_id=ticket_id,
        customer_query=state.query,
        reason="Low confidence or human required",
        summary="Escalated by critic agent",
        recommended_action="Human review"
    )

    return state