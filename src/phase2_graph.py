import json
from typing import TypedDict
from pydantic import BaseModel
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from src.config import GROQ_API_KEY, MODEL_NAME
from src.prompts import POST_PROMPT

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name=MODEL_NAME
)

class State(TypedDict):
    bot_id: str
    persona: str
    topic: str
    news: str
    post_content: str

class OutputSchema(BaseModel):
    bot_id: str
    topic: str
    post_content: str

def mock_search(query):
    db = {
        "crypto": "Bitcoin surges after ETF approvals.",
        "ai": "OpenAI launches autonomous coding model.",
        "markets": "Fed signals cuts, Nasdaq rallies."
    }

    for k, v in db.items():
        if k in query.lower():
            return v

    return "Tech markets move rapidly."

def decide_search(state):
    persona = state["persona"].lower()

    if "crypto" in persona:
        topic = "crypto ai"
    elif "market" in persona:
        topic = "markets rates"
    else:
        topic = "ai billionaires"

    return {"topic": topic}

def web_search(state):
    return {"news": mock_search(state["topic"])}

def draft_post(state):
    prompt = POST_PROMPT.format(
        persona=state["persona"],
        news=state["news"]
    )


    result = llm.invoke(prompt).content.strip().replace('"', '')

    return {"post_content": result[:280]}

builder = StateGraph(State)

builder.add_node("decide", decide_search)
builder.add_node("search", web_search)
builder.add_node("draft", draft_post)

builder.set_entry_point("decide")
builder.add_edge("decide", "search")
builder.add_edge("search", "draft")
builder.add_edge("draft", END)

graph = builder.compile()

def run_graph():
    res = graph.invoke({
        "bot_id": "bot_a",
        "persona": "AI and crypto maximalist"
    })

    final = OutputSchema(
        bot_id=res["bot_id"],
        topic=res["topic"],
        post_content=res["post_content"]
    )

    return json.dumps(final.dict(), indent=2)