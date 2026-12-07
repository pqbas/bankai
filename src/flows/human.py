from langchain_core.runnables import RunnableConfig

from flows.steps import open_case
from state import State, customer


def human(state: State, config: RunnableConfig) -> dict:
    fact = open_case(state, customer(config), None, None, [], urgent=False)
    return {"facts": [fact]}
