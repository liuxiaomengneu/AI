from llm_model.model_init import llm_qwen2_32B
from prompt_template import ASSISTANT_PROMPT_TEMPLATE, TOPIC_PROMPT_TEMPLATE, ANTONYM_PROMPT_TEMPLATE, \
    HOST_PROMPT_TEMPLATE_BASE, CHAT_PROMPT_TEMPLATE, CHAT_PROMPT_TEMPLATE2, COMBINE_PROMPT_TEMPLATE

# 1 字符串提示词模板使用
chain = TOPIC_PROMPT_TEMPLATE | llm_qwen2_32B
# res = chain.invoke({"topic": "人工智能"})
# print(res)

# 2 聊天提示词模板使用
chain = ASSISTANT_PROMPT_TEMPLATE | llm_qwen2_32B
# res = chain.invoke({"type": "AI", "text": "帮我写一篇关于人工智能的文章"})
# print(res)

# 3 ICL：In-context-learn，few shot提示词模板使用
chain = ANTONYM_PROMPT_TEMPLATE | llm_qwen2_32B
# res = chain.invoke({"input": "poor"})
# print(res)

# 4 消息占位符
chain = HOST_PROMPT_TEMPLATE_BASE | llm_qwen2_32B
# res = chain.invoke({"user_input":[HumanMessage(content = "说一个笑话")]}) #消息占位符，这里要输入整个消息对象
# print(res)

# 5 综合例子:两种是一样的
chain = CHAT_PROMPT_TEMPLATE | llm_qwen2_32B
# res = chain.invoke({"msgs":[HumanMessage(content = "9☺7结果是什么")]})
# res2 = chain.invoke({"msgs":["human", "9☺7结果是什么"]})
# print(res2)

# 6 综合例子2
chain = CHAT_PROMPT_TEMPLATE2 | llm_qwen2_32B
# res = chain.invoke({"type": "AI", "userinput": "9☺7结果是什么"})
# print(res)

# 7 组合使用
chain = COMBINE_PROMPT_TEMPLATE | llm_qwen2_32B
res = chain.invoke({"topic": "人工智能", "language": "English", "type": "humours"})
print(res)