from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from flows.block_card import block_card
from flows.card_status import card_status
from flows.human import human
from flows.transactions import transactions
from flows.unrecognized_charge import unrecognized_charge
from nodes.classify import classify
from nodes.respond import respond
from state import State

FLOWS = ["card_status", "transactions", "block_card", "unrecognized_charge", "human"]


def route(state: State) -> str:
    if state["intent"] in FLOWS:
        return state["intent"]
    return "respond"


builder = StateGraph(State)
builder.add_node("classify", classify)
builder.add_node("card_status", card_status)
builder.add_node("transactions", transactions)
builder.add_node("block_card", block_card)
builder.add_node("unrecognized_charge", unrecognized_charge)
builder.add_node("human", human)
builder.add_node("respond", respond)

builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", route, FLOWS + ["respond"])
for flow in FLOWS:
    builder.add_edge(flow, "respond")
builder.add_edge("respond", END)

agent = builder.compile(checkpointer=InMemorySaver())
