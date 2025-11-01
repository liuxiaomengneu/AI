from typing import TypedDict

from langgraph.constants import START, END
from langgraph.graph import StateGraph


class InputState(TypedDict):
    question : str

class OutputState(TypedDict):
    answer : str

class OverallState(InputState,OutputState):
    pass

def answer_node(state: InputState):
    return {"answer":"bye", "question":state["question"]}

builder = StateGraph(OverallState, input_schema= InputState, output_schema= OutputState)
builder.add_node(answer_node)
builder.add_edge(START, "answer_node")
builder.add_edge("answer_node", END)
graph = builder.compile()

print(graph.invoke({"question":"hi"}))
