from langchain_core.runnables import RunnableConfig

import tools
from flows.steps import NOT_SELECTED, choose_card
from state import State, customer


def transactions(state: State, config: RunnableConfig) -> dict:
    customer_id = customer(config)

    card = choose_card(customer_id)
    if card is None:
        return {"facts": [NOT_SELECTED]}

    txs = tools.recent_transactions(customer_id, card["last4"])
    facts = ["Se le muestran al cliente los movimientos de la tarjeta seleccionada en pantalla."]
    return {"card": card, "transactions": txs, "facts": facts}
