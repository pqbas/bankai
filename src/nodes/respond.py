from langchain_core.messages import SystemMessage

from model import model
from state import State

RESPOND_PROMPT = (
    "Eres Bankai, el agente de soporte de tarjetas de un banco. "
    "Responde breve, en el idioma del cliente (español o portugués), usando solo estos hechos.\n{facts}"
)

NO_FACTS = (
    "No hay hechos. Si el cliente saluda, preséntate y di que puedes mostrar sus tarjetas y movimientos, "
    "bloquear una tarjeta o ayudar con un cargo que no reconoce. Si pide otra cosa, dile que no puedes "
    "resolverlo por el chat y ofrécele un asesor."
)


def respond(state: State) -> dict:
    facts = "\n".join(state["facts"]) or NO_FACTS
    response = model.invoke([SystemMessage(RESPOND_PROMPT.format(facts=facts))] + state["messages"])
    return {"messages": [response]}
