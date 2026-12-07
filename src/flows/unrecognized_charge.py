from langchain_core.runnables import RunnableConfig

import tools
from flows.steps import (
    NOT_SELECTED,
    block_and_verify,
    choose_card,
    confirm_block,
    open_case,
)
from state import State, customer


def unrecognized_charge(state: State, config: RunnableConfig) -> dict:
    customer_id = customer(config)

    card = choose_card(customer_id)
    if card is None:
        return {"facts": [NOT_SELECTED]}

    txs = tools.recent_transactions(customer_id, card["last4"])
    facts = ["Se le muestran al cliente los movimientos de la tarjeta seleccionada en pantalla."]

    if card["status"] != "active":
        facts.append("La tarjeta seleccionada no está activa y no se puede bloquear.")
    elif confirm_block(card):
        card = block_and_verify(customer_id, card)
        if card["status"] == "blocked":
            facts.append("La tarjeta seleccionada quedó bloqueada, verificado al releerla.")
        else:
            facts.append("El bloqueo de la tarjeta seleccionada falló y sigue activa.")
    else:
        facts.append("El cliente canceló el bloqueo con el botón.")

    urgent = card["status"] == "active"
    facts.append(open_case(state, customer_id, card, txs, facts, urgent))
    return {"card": card, "transactions": txs, "facts": facts}
