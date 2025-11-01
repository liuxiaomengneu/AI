#多模态的聊天机器人
from langchain_core.runnables import RunnableWithMessageHistory, RunnablePassthrough

from examples.chatbot.chat_history import get_session_history, summarize_messages
from examples.chatbot.prompt_template import chat_prompt
from llm_model.model_init import llm_qwen2_32B
# 1．多模型凋用和多模恋模型的凋用
# 2．保存历史聊天记录
# 3. 修剪聊天上下文
# 4．形成摘要记忆
# 5．拥有web界面，方便用户使用
# 6．可以在线录制语音
# 7．可以处理语音、图片和视频

#一、基础的保存上下文对话机器人
chain = chat_prompt | llm_qwen2_32B

chain_with_messages_history = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key= "input",           #要和prompt中的变量对应上
    history_messages_key= "chat_history"   #要和prompt中的变量对应上
)

# get_session_history 函数的参数通过config传递：固定用法
# res1 = chain_with_messages_history.invoke({"input": "你好,我是习近平"}, config={"configurable": {"session_id":"xxx"}})
# print(res1)
#
# res2 = chain_with_messages_history.invoke({"input": "我是谁"}, config={"configurable": {"session_id":"xxx"}})
# print(res2)

#这种方案上下文长了，超过上下文长度，因此更新成二种的方案

#二、上下文摘要
#RunnablePassthrough作用是将输入的参数原封不动的传递给下一个Runnable，而assign方法允许在保留原始输入的同时添加新的键值对，如message_summarized的值是True/false，下游其实用不到
final_chain = (RunnablePassthrough.assign(message_summarized = summarize_messages) | chain_with_messages_history)
res1 = chain_with_messages_history.invoke({"input": "你好,我是习近平", "config":{"configurable": {"session_id":"xxx"}}},#这里是因为summarize_messages(current_input)中current_input只能拿到input的值
                                          config={"configurable": {"session_id":"xxx"}})
print(res1)

res2 = chain_with_messages_history.invoke({"input": "我是谁", "config":{"configurable": {"session_id":"xxx"}}},
                                          config={"configurable": {"session_id":"xxx"}})
print(res2)