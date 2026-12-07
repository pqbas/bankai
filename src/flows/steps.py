from langgraph.types import interrupt

import tools
from state import State

NOT_SELECTED = "El cliente no seleccionó una de sus tarjetas."


def choose_card(customer_id: str) -> dict | None:
    cards = tools.list_cards(customer_id)

    options = []
    for card in cards:
        options.append(card["last4"])
    selected = interrupt({"type": "select_card", "cards": options})

    for card in cards:
        if card["last4"] == selected:
            return card
    return None


def confirm_block(card: dict) -> bool:
    decision = interrupt({"type": "confirm_block", "last4": card["last4"]})
    return decision == "approve"


def block_and_verify(customer_id: str, card: dict) -> dict:
    tools.block_card(customer_id, card["last4"])
    return tools.get_card(customer_id, card["last4"])


def open_case(
    state: State,
    customer_id: str,
    card: dict | None,
    transactions: list[dict] | None,
    facts: list[str],
    urgent: bool,
) -> str:
    words = []
    for message in state["messages"]:
        if message.type == "human":
            words.append(message.content)

    ref = tools.file_handoff(
        customer_id=customer_id,
        intent=state["intent"],
        urgent=urgent,
        card=card,
        transactions=transactions,
        facts=facts,
        customer_words=words,
    )
    if urgent:
        return f"Se abrió el caso urgente {ref} para un asesor."
    return f"Se abrió el caso {ref} para un asesor."
