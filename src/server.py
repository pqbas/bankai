from fastapi import FastAPI, Header
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
from langgraph.types import Command
from pydantic import BaseModel

from graph import agent

app = FastAPI()


class ChatRequest(BaseModel):
    thread_id: str
    message: str


class ResumeRequest(BaseModel):
    thread_id: str
    choice: str


def session_config(customer_id: str, thread_id: str) -> RunnableConfig:
    return {"configurable": {"thread_id": f"{customer_id}:{thread_id}", "customer_id": customer_id}}


def to_response(state: dict) -> dict:
    if "__interrupt__" in state:
        return {"interrupt": state["__interrupt__"][0].value}

    return {
        "reply": state["messages"][-1].text,
        "cards": state.get("cards"),
        "transactions": state.get("transactions"),
    }


@app.post("/chat")
def chat(request: ChatRequest, x_customer_id: str = Header()) -> dict:
    config = session_config(x_customer_id, request.thread_id)
    state = agent.invoke({"messages": [HumanMessage(content=request.message)]}, config)
    return to_response(state)


@app.post("/resume")
def resume(request: ResumeRequest, x_customer_id: str = Header()) -> dict:
    config = session_config(x_customer_id, request.thread_id)
    state = agent.invoke(Command(resume=request.choice), config)
    return to_response(state)
