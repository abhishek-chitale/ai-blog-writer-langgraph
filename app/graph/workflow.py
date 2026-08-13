from langgraph.graph import StateGraph, START, END
from app.graph.state import ChatState
from app.graph.nodes import orchestrator, workers, reducer
from app.graph.edges import fanout

def build_workflow():
    graph = StateGraph(ChatState)
    graph.add_node("orchestrator", orchestrator)
    graph.add_node("workers", workers)
    graph.add_node("reducer", reducer)
    graph.add_edge(START, "orchestrator")
    graph.add_conditional_edges("orchestrator", fanout, ["workers"])
    graph.add_edge("workers", "reducer")
    graph.add_edge("reducer", END)
    return graph.compile()

workflow = build_workflow()

def generate_blog(topic: str) -> str:
    if not topic or not topic.strip():
        raise ValueError("Topic cannot be empty.")
    return workflow.invoke({"topic": topic.strip()})["final"]
