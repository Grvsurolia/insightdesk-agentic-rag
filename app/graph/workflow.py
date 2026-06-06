from langgraph.graph import (
    StateGraph,
    END
)

from app.models.schemas import AgentState

from app.agents.orchestrator import run as orchestrator
from app.agents.intent_classifier import run as intent_agent
from app.agents.knowledge_agent import run as knowledge_agent
from app.agents.answer_agent import run as answer_agent
from app.agents.critic_agent import run as critic_agent
from app.agents.escalation_agent import run as escalation_agent

def route_after_critic(
    state: AgentState
):
    if state.critic.escalate:
        return "escalate"

    return "answer"

def build_graph():

    graph = StateGraph(
        AgentState
    )

    graph.add_node(
        "orchestrator",
        orchestrator
    )

    graph.add_node(
        "intent",
        intent_agent
    )

    graph.add_node(
        "knowledge",
        knowledge_agent
    )

    graph.add_node(
        "answer",
        answer_agent
    )

    graph.add_node(
        "critic",
        critic_agent
    )

    graph.add_node(
        "escalation",
        escalation_agent
    )
    graph.set_entry_point(
        "orchestrator"
    )

    graph.add_edge(
        "orchestrator",
        "intent"
    )

    graph.add_edge(
        "intent",
        "knowledge"
    )

    graph.add_edge(
        "knowledge",
        "answer"
    )

    graph.add_edge(
        "answer",
        "critic"
    )
    graph.add_conditional_edges(
        "critic",
        route_after_critic,
        {
            "answer": END,
            "escalate": "escalation"
        }
    )

    graph.add_edge(
        "escalation",
        END
    )
    return graph.compile()