from dotenv import load_dotenv
load_dotenv()

import os
from langchain_tavily import TavilySearch      
from langchain_google_genai import ChatGoogleGenerativeAI
from state import ResearchState

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",        
    google_api_key=os.getenv("GEMINI_API_KEY")
).with_retry(stop_after_attempt=5)    

tool = TavilySearch(max_results=5)             

def search_web(state: ResearchState) -> dict:
    """Node 1: Fetch information from the web"""
    print(f"\n🔍 Searching: {state['query']}")
    raw = tool.invoke({"query": state["query"]})
    formatted = []
    for r in raw:
        # defensive: handle both dict and string results
        if isinstance(r, dict):
            url     = r.get("url", "")
            content = r.get("content", "")
            formatted.append(f"SOURCE: {url}\n{content}")
        else:
            formatted.append(str(r))
    return {"search_results": formatted}

def write_draft(state: ResearchState) -> dict:
    """Node 2: Write or revise the report"""
    rev = state.get("revision_count", 0)
    print(f"\n✍️  Writing draft #{rev + 1}...")
    rev      = state.get("revision_count", 0)
    feedback = state.get("review_feedback", "")
    instruct = "Write a first draft." if rev == 0 else f"Revise based on: {feedback}"

    prompt = f"""You are a research analyst. {instruct}
TOPIC: {state["query"]}
SOURCES:
{chr(10).join(state["search_results"][:3])}

Format your response as:
# Executive Summary
# Key Findings
# Analysis
# Conclusion"""

    response = llm.invoke(prompt)
    return {"draft": response.content, "revision_count": rev + 1}

def review_draft(state: ResearchState) -> dict:
    """Node 3: Accept the report or send back for revision"""
    print(f"\n🔎 Reviewing draft...")
    if state.get("revision_count", 0) >= 2:
        return {"final_report": state["draft"]}

    result = llm.invoke(f"""Review this research report 1-10.

{state["draft"]}

Respond ONLY in this exact format:
SCORE: [1-10]
VERDICT: ACCEPT or REVISE
FEEDBACK: [one specific improvement if REVISE]""")

    if "VERDICT: ACCEPT" in result.content:
        return {"final_report": state["draft"]}

    lines    = result.content.split("\n")
    fb_lines = [l for l in lines if l.startswith("FEEDBACK:")]
    feedback = fb_lines[0].replace("FEEDBACK:", "").strip() if fb_lines else ""
    return {"review_feedback": feedback}