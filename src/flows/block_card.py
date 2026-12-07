from langchain_core.runnables import RunnableConfig

from flows.steps import (
    NOT_SELECTED,
    block_and_verify,
    choose_card,
    confirm_block,
    open_case,
)
from state import State, customer


def block_card(state: State, config: RunnableConfig) -> dict:
    customer_id = customer(config)

    card = choose_card(customer_id)
    if card is None:
        return {"facts": [NOT_SELECTED]}

    if card["status"] != "active":
        return {"card": card, "facts": ["La tarjeta seleccionada no está activa y no se puede bloquear."]}

    if not confirm_block(card):
        return {"card": card, "facts": ["El cliente canceló el bloqueo con el botón."]}

    card = block_and_verify(customer_id, card)
    if card["status"] == "blocked":
        return {"card": card, "facts": ["La tarjeta seleccionada quedó bloqueada, verificado al releerla."]}

    facts = ["El bloqueo de la tarjeta seleccionada falló y sigue activa."]
    facts.append(open_case(state, customer_id, card, None, facts, urgent=True))
    return {"card": card, "facts": facts}
