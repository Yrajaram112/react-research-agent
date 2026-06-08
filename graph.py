from dotenv import load_dotenv
load_dotenv()

from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from state import ResearchState
from nodes import search_web, write_draft, review_draft

def route_after_review(state) -> str:
    return "done" if state.get("final_report") else "needs_work"

graph = StateGraph(ResearchState)
graph.add_node("search", search_web)
graph.add_node("write",  write_draft)
graph.add_node("review", review_draft)
graph.set_entry_point("search")
graph.add_edge("search", "write")
graph.add_edge("write",  "review")
graph.add_conditional_edges(
    "review",
    route_after_review,
    {"done": END, "needs_work": "write"}
)

agent = graph.compile(checkpointer=MemorySaver())