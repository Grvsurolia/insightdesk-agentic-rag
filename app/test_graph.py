from app.graph.workflow import build_graph
from app.models.schemas import AgentState


graph = build_graph()

result = graph.invoke(
    AgentState(
        query="How do I export my data?"
    )
)

print(result)