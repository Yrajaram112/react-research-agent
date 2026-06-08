# AI Research Agent

A ReAct agent built with LangGraph that researches any topic, writes a structured
report, self-reviews the quality, and revises until satisfied.

## Architecture
search_web → write_draft → review_draft
↑               |
└── revise ─────┘  (loops if quality < threshold, max 2x)

## Stack
- LangGraph — state machine / agent framework
- Gemini 2.5 Flash — LLM (via langchain-google-genai)  
- Tavily — web search
- MemorySaver — checkpointing

## Run

```bash
python -m venv venv && venv\Scripts\activate
pip install langgraph langchain-google-genai langchain-tavily python-dotenv
cp .env.example .env   # add your keys
python run.py
```

## Agentic patterns used
- **Reflection** — review_draft checks quality and loops back
- **Tool use** — search_web calls Tavily
- **Planning** — write_draft structures output into sections