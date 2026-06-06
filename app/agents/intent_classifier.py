from app.models.schemas import (
    AgentState,
    IntentClassification
)


def run(state: AgentState):

    query = state.query.lower()

    intent = "how_to"

    if "bill" in query:
        intent = "billing"

    elif "password" in query:
        intent = "account"

    elif "error" in query:
        intent = "bug"

    elif any(
        word in query
        for word in [
            "angry",
            "worst",
            "garbage",
            "cancel",
            "hate"
        ]
    ):
        intent = "complaint"

    state.intent = IntentClassification(
        intent=intent,
        urgency="high" if intent == "complaint" else "low",
        confidence=0.95,
        needs_human=(intent == "complaint")
    )

    return state