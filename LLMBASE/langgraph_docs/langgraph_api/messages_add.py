from email import message_from_string
from time import time, sleep
from typing import Annotated
from xml.dom.minicompat import StringTypes

from operator import add
from langchain_core.messages import AnyMessage, AIMessage, HumanMessage
from langgraph.cache.memory import InMemoryCache
from langgraph.types import CachePolicy
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, add_messages

from langgraph_docs.langfuse_init import langfuse_handler


def my_add(left, right):
    """Can also import `add` from the `operator` built-in."""
    return left + right

#一、定义State: TypedDict、Pydantic、dataclass都可以
class State(TypedDict):
    messages : Annotated[list[AnyMessage], add_messages] #使用add_messages替代add:对messages的格式做了适配
    extra_field: int



def node(state: State):
    print(state)
    print("node excute \n")
    messags = state["messages"]
    new_message = AIMessage(f'''hello''')
    return {"messages":  messags, "extra_field":11}

builder = StateGraph(State)
builder.add_node(node,cache_policy=CachePolicy(ttl=120))
builder.set_entry_point("node")
graph = builder.compile(cache=InMemoryCache()).with_config({"callbacks": [langfuse_handler]})

#openai格式messages
input_message = {"role": "user", "content": "Hi"}

for i in range(10):
    print("-----------------------------------------------start-----------------------------------------------\n")
    res = graph.invoke({"messages": [input_message]})
    print("-----------------------------------------------end-----------------------------------------------\n")



