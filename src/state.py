from langchain_core.runnables import RunnableConfig
from langgraph.graph import MessagesState


class State(MessagesState):
    intent: str
    card: dict | None
    cards: list[dict] | None
    transactions: list[dict] | None
    facts: list[str]


def customer(config: RunnableConfig) -> str:
    return config["configurable"]["customer_id"]
