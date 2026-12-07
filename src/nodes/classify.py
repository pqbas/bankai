from typing import Literal

from langchain_core.messages import SystemMessage
from pydantic import BaseModel

from model import model
from state import State

CLASSIFY_PROMPT = (
    "Clasifica el último mensaje del cliente en el chat de soporte de tarjetas de un banco. "
    "Usa la conversación previa para entender a qué se refiere."
)


class Request(BaseModel):
    intent: Literal["card_status", "transactions", "block_card", "unrecognized_charge", "human", "other"]


def classify(state: State) -> dict:
    classifier = model.with_structured_output(Request, method="json_schema")
    request = classifier.invoke([SystemMessage(CLASSIFY_PROMPT)] + state["messages"])
    return {
        "intent": request.intent,
        "card": None,
        "cards": None,
        "transactions": None,
        "facts": [],
    }
