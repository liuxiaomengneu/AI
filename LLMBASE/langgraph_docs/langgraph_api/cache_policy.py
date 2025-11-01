from langgraph.graph import StateGraph
from langgraph.types import CachePolicy
from langgraph.cache.memory import InMemoryCache

def node_function(state):
    print("Node executed!")  # 用于观察是否命中缓存
    return {"result": state["value"] * 2}

builder = StateGraph(dict)

builder.add_node(
    "my_node",
    node_function,
    cache_policy=CachePolicy(ttl=120),  # 缓存 120 秒
)#只要保证每个node的输入不变，即可触发缓存

builder.set_entry_point("my_node")
graph = builder.compile(
    cache=InMemoryCache()
)

# ---- 执行 ----
result1 = graph.invoke({"value": 20})
result1 = graph.invoke({"value": 21})
result2 = graph.invoke({"value": 21})
result3 = graph.invoke({"value": 21})
result4 = graph.invoke({"value": 21})
result5 = graph.invoke({"value": 21})
result6 = graph.invoke({"value": 21})
result7 = graph.invoke({"value": 99})
