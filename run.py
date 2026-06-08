from dotenv import load_dotenv
load_dotenv()

from graph import agent

# ── helper so we don't repeat boilerplate ──────────────────────────
def research(query: str, thread_id: str) -> str:
    config = {"configurable": {"thread_id": thread_id}}
    result = agent.invoke(
        {
            "query":           query,
            "search_results":  [],
            "revision_count":  0,
            "final_report":    None,
            "draft":           "",
            "review_feedback": ""
        },
        config=config
    )
    return result["final_report"]

# ── Turn 1: research a topic ────────────────────────────────────────
report = research(
    query="Best AI agent frameworks in 2025",
    thread_id="session-1"          # unique ID per topic
)
print(report)

# ── Turn 2: completely different topic, fresh thread ────────────────
report2 = research(
    query="Quantum computing basics",
    thread_id="session-2"
)
print(report2)

# ── What multi-turn memory ACTUALLY means in LangGraph ─────────────
# MemorySaver lets you RESUME a paused graph or retry a failed run
# on the same thread. It does NOT mean "the agent remembers your
# conversation" like a chatbot. For a chatbot-style memory, you'd
# store conversation history in the State and pass it to the LLM.