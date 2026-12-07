from data import CARDS, CASES, TRANSACTIONS


def own_card(customer_id: str, last4: str) -> dict:
    card = CARDS.get(last4)
    if card is None or card["customer_id"] != customer_id:
        raise ValueError(f"card {last4} not found")
    return card


def summary(last4: str, card: dict) -> dict:
    return {"last4": last4, "type": card["type"], "status": card["status"]}


def list_cards(customer_id: str) -> list[dict]:
    return [summary(k, v) for k, v in CARDS.items() if v["customer_id"] == customer_id]


def get_card(customer_id: str, last4: str) -> dict:
    return summary(last4, own_card(customer_id, last4))


def recent_transactions(customer_id: str, last4: str) -> list[dict]:
    own_card(customer_id, last4)
    return TRANSACTIONS[last4]


def block_card(customer_id: str, last4: str) -> None:
    card = own_card(customer_id, last4)
    if card["status"] != "active":
        raise ValueError("card is not active")
    card["status"] = "blocked"


def file_handoff(
    customer_id: str,
    intent: str,
    urgent: bool,
    card: dict | None,
    transactions: list[dict] | None,
    facts: list[str],
    customer_words: list[str],
) -> str:
    ref = f"CASO-{len(CASES) + 1:04d}"
    CASES.append(
        {
            "ref": ref,
            "customer_id": customer_id,
            "intent": intent,
            "urgent": urgent,
            "card": card,
            "transactions": transactions,
            "facts": facts,
            "customer_words": customer_words,
        }
    )
    return ref
