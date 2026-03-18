from langgraph.graph import StateGraph
from typing import TypedDict, Optional
from tools import MCPTools

tools = MCPTools()

class AgentState(TypedDict):
    query: str
    signal: Optional[list]
    result: Optional[str]

# ---- Nodes ---- #

def parse_input(state: AgentState):
    query = state["query"]

    # Dummy parsing (you can replace with LLM)
    if "rms" in query:
        return {**state, "signal": [1.0, 2.0, 3.0, 4.0]}
    elif "peak" in query:
        return {**state, "signal": [1.0, 5.0, 2.0]}
    
    return state


def decide_tool(state: AgentState):
    query = state["query"]

    if "rms" in query:
        return "rms"
    elif "peak" in query:
        return "peak"

    return "none"


def call_rms(state: AgentState):
    value = tools.compute_rms(state["signal"])
    return {**state, "result": f"RMS = {value}"}


def call_peak(state: AgentState):
    value = tools.detect_peak(state["signal"])
    return {**state, "result": f"Peak = {value}"}


def finalize(state: AgentState):
    return state


# ---- Graph ---- #

def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("parse", parse_input)
    builder.add_node("rms", call_rms)
    builder.add_node("peak", call_peak)
    builder.add_node("final", finalize)

    builder.set_entry_point("parse")

    builder.add_conditional_edges(
        "parse",
        decide_tool,
        {
            "rms": "rms",
            "peak": "peak",
            "none": "final"
        }
    )

    builder.add_edge("rms", "final")
    builder.add_edge("peak", "final")

    return builder.compile()