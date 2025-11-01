from typing import TypedDict

from langgraph.constants import START, END
from langgraph.graph import StateGraph


class OverallState(TypedDict):
    msg : str

class Node1Output(TypedDict):
    private_data: str

class Node2Output(TypedDict):
    private_data: str


def Node1(state: OverallState) -> Node1Output :
    print(f'''Node1 input: {state} \n\t output : Node1 output''')
    return {"private_data":"Node1 output"}

def Node2(state : Node1Output) -> Node2Output:
    print(f'''Node2 input: {state} \n\t output : Node2 output''')
    return {"private_data" :"Node2 output"}

def Node3(state : Node2Output) -> OverallState:
    print(f'''Node3 input: {state} \n\t output : Node3 output''')
    return {"msg":"Node3output"}


builder = StateGraph(OverallState).add_sequence([Node1, Node2, Node3]) #等价于add(Node1)...以及add_edge("Node1","Node2")...

builder.add_edge(START, "Node1")
graph = builder.compile()
res = graph.invoke({"msg":1})
print(res)

