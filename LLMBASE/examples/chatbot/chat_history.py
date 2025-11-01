#存储在内存
from langchain_core.chat_history import InMemoryChatMessageHistory
from llm_model.model_init import llm_qwen2_32B
from prompt_template import summary_prompt_template


store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()        #langchain保存历史消息
    return store[session_id]

#超过2条以上的消息要做总结
def summarize_messages(current_input):
    session_id  =  current_input['config']['configurable']['session_id'] #chatbot中的input中的seession_id
    if not session_id:
        raise ValueError("session_id is required")

    history = get_session_history(session_id)
    messages = history.messages
    if len(messages) <= 0:
        return False

    #剪辑消息列表
    last_two_messages = messages[-2:]  #保留的消息
    messages_to_summarize = messages[:-2] #要总结的消息

    # 使用langchain的summarize方法
    summary_chain = summary_prompt_template | llm_qwen2_32B
    summary_messages = summary_chain.invoke(
        {"chat_history" : messages_to_summarize} #直接传入是列表
    )

    #重建历史记录
    history.clear()
    history.add_message(summary_messages)
    for msg in last_two_messages:
        history.add_message(msg)

    return True