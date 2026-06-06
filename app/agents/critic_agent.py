from app.models.schemas import (
    AgentState,
    CriticReview
)


def run(state: AgentState):

    escalate = False

    if state.intent.needs_human:
        escalate = True

    state.critic = CriticReview(
        grounded=True,
        confidence=0.90,
        contains_pii=False,
        hallucination_detected=False,
        escalate=escalate
    )

    return state