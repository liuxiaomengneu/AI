from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, MessagesPlaceholder, \
    HumanMessagePromptTemplate

# 系统提示词 + 历史消息 + 用户输入
chat_prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("你是一个智能助理"),
    MessagesPlaceholder(variable_name="chat_history", optional=True),
    HumanMessagePromptTemplate.from_template("{input}")
])



# 总结提示词
summary_prompt_template = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("请将以下对话历史压缩为一条保留关键信息的摘要信息"),
    MessagesPlaceholder("chat_history"),
    HumanMessagePromptTemplate.from_template("请生成包含上述对话的核心内容和摘要，保留重要事实和决策")
])
