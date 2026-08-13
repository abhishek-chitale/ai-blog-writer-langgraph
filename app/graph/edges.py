from langgraph.types import Send

def fanout(state):
    return [
        Send("workers", {
            "topic": state["topic"],
            "plan": state["plan"],
            "task": task,
        })
        for task in state["plan"].tasks
    ]
