from langchain_core.runnables import RunnableConfig

import tools
from state import State, customer


def card_status(state: State, config: RunnableConfig) -> dict:
    cards = tools.list_cards(customer(config))
    return {"cards": cards, "facts": ["Se le muestran al cliente sus tarjetas en pantalla."]}
