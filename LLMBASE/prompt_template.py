#langchain 提供了以下几种提示词模板
#1、字符串提示词模板：用于格式化单个字符串，通常用于更简单的输入
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate, MessagesPlaceholder, \
    FewShotChatMessagePromptTemplate

TOPIC_PROMPT_TEMPLATE = PromptTemplate.from_template("帮我生成一个简短关于{topic}的文章")
#print(prompt_template.format(topic="人工智能"))
#print(prompt_template.invoke({"topic":"人工智能"}))
#以上两种都可以，这两种的提示词模板都是Runnable对象，都可以调用invoke


#2、聊天提示词模板：用于格式化消息列表，这些模板由一系列模板组成
# 消息类型：langchain提供了几种消息类，都是基于BaseMessage的子类
# 1、HumanMessage：表示人类消息，用于表示用户的输入
# 2、AIMessage：表示AI消息，用于表示AI的回复
# 3、SystemMessage：表示系统消息，用于表示系统的提示词
# 4、ToolMessage：表示工具消息，用于表示工具的回复
from langchain_core.prompts.chat import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate
)
#
ASSISTANT_PROMPT_TEMPLATE = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template("你是一个{type}助手"),
        HumanMessagePromptTemplate.from_template("{text}")
    ]
)
#
# prompt_template2 = ChatPromptTemplate.from_messages(
#     [
#         ("system","你是一个助手，你将帮助用户生成一个简短关于{topic}的文章"),
#         ("user","{text}")
#     ]
# )
# #这两种模板都可以使用format_prompt方法来格式化提示词，是一样的
# prompt1 = ASSISTANT_PROMPT_TEMPLATE.format_prompt(topic="人工智能", text="帮我写一篇关于人工智能的文章")
# prompt2 = ASSISTANT_PROMPT_TEMPLATE.invoke({"topic":"人工智能", "text":"帮我写一篇关于人工智能的文章"})


#3、FewShot提示词模板
examples = [
    {"word": "happy", "antonym": "sad"},
    {"word": "tall", "antonym": "short"},
]
antonym_base_prompt = PromptTemplate.from_template("""
Word: {word}
Antonym: {antonym}\n
""")
ANTONYM_PROMPT_TEMPLATE = FewShotPromptTemplate(
    examples=examples,
    example_prompt=antonym_base_prompt, #fewshot的提示词模板由langchain填充
    suffix="word: {input}\nantonym:",
    input_variables=["input"]
)

#4、变量占位符和消息占位符
#变量占位符：如以上的topic、text、input等，都是变量占位符，用于填充提示词模板中的变量

#消息占位符：如以上的system、user等，都是消息占位符，用于填充聊天提示词模板中的消息
HOST_PROMPT_TEMPLATE_BASE = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template("你是一个性感的主持人"),
        MessagesPlaceholder("user_input")
    ]
)


# 5、综合例子
#few shot
examples = [
    {"input": "2☺3结果是什么", "output": "结果是5"},
    {"input": "5☺3结果是什么", "output": "结果是8"},
]

#few shot提示词模板：自动填充的
base_prompt = ChatPromptTemplate.from_messages(
    [
        ("human", "{input}"),
        ("ai", "{output}")
    ]
)

#few shot提示词模板
few_shot_prompt_template = FewShotChatMessagePromptTemplate(
    examples=examples,
    example_prompt=base_prompt
)

#最终的包含few shot的chat prompt template
CHAT_PROMPT_TEMPLATE = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template("你是一个智能AI助理"),
        few_shot_prompt_template,
        MessagesPlaceholder("msgs"),
    ]
)

CHAT_PROMPT_TEMPLATE2 = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template("你是一个智能{type}助理"),
        few_shot_prompt_template,
        HumanMessagePromptTemplate.from_template("{userinput}")
    ]
)

# 7 提示词模板可以组合
COMBINE_PROMPT_TEMPLATE = (  # 外层模板
    PromptTemplate.from_template("帮我生成一个简短关于{topic}的文章")
    + PromptTemplate.from_template(", 要求：1、请用{language}语言生成")
    + "要求2：适用{type}风格"
)

# 8 QUESTION_JSON_PROMPT_TEMPLATE
QUESTION_JSON_PROMPT_TEMPLATE = PromptTemplate.from_template(
    """
    请根据以下问题，生成一个json格式的答案，答案中包含一个字典，字典中包含一个键为"answer"的键值对，键值对的值为问题的答案；"followup_questions"表示接下来该问的问题。
    问题：{question}
    """
)

QUESTION_JSON_PROMPT_TEMPLATE2 = ChatPromptTemplate.from_template(
    """
    请根据以下问题，生成一个json格式的答案，答案中包含一个字典，字典中包含一个键为"answer"的键值对，键值对的值为问题的答案；"followup_questions"表示接下来该问的问题。
    问题：{question}
    """
)