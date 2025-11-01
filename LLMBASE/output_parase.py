#大模型输出解析器：解析大模型的输出
from typing import Optional

from langchain_core.output_parsers import StrOutputParser, SimpleJsonOutputParser
from pydantic import BaseModel, Field

from prompt_template import TOPIC_PROMPT_TEMPLATE, QUESTION_JSON_PROMPT_TEMPLATE2
from llm_model.model_init import llm_qwen2_32B


#一、字符串输出解析器：StrOutputParser,是一个类，StrOutputParser()表示实例化一个对象
chain1 = TOPIC_PROMPT_TEMPLATE | llm_qwen2_32B
#resp1 = chain1.invoke({"topic": "人工智能"})
#resp1是一个AIMESSAGE对象，AIMESSAGE对象有一个content属性，content属性是一个字符串

chain2 = TOPIC_PROMPT_TEMPLATE | llm_qwen2_32B | StrOutputParser()
#resp2 = chain1.invoke({"topic": "人工智能"})
#resp2是一个字符串，是content的内容

#二、结构化输出：.with_structured_output()
#国内外大部分模型都可以，比如openai、qwen，但是ds模型不行，官网也说了
#生成一个文章，五个属性
# 适用pydantic定义一个类：是python开发大模型等其他开发，最最常用的数据结构类
class Article(BaseModel):
    """文章的结构类"""

    title: str = Field(description="文章的标题")
    setup: str = Field(description="文章的简介")
    content: str = Field(description="文章的内容")
    summary: str = Field(description="文章的总结")
    level: Optional[int] = Field(description="文章的难度级别")  #Optional表示可选的意思，可以有可以没有

#with_structured_output返回的是Runnable对象
runnable = llm_qwen2_32B.with_structured_output(Article)
chain = TOPIC_PROMPT_TEMPLATE | runnable
#resp = chain.invoke({"topic": "人工智能"})
#print(resp)#Article(title='人工智能：塑造未来的力量', setup='随着技术的飞速发展，人工智能（AI）已经成为我们日常生活中不可或缺的一部分。', content='从智能手机上的语音助手到自动驾驶汽车，AI的应用无处不在。它不仅提高了效率，还开启了无数创新的可能性。', summary='尽管存在挑战和争议，人工智能的发展势头不可阻挡。通过负责任的研究和应用，我们可以确保这一强大工具为人类带来积极的变化。', level=1)
#返回的结果不再是AIMESSAGE对象，而是Article对象

#转成json:先转成字典，再转成json字符串
# json_str = json.dumps(resp.dict())
# print(json_str)


#三、SimpleJsonOutputParser
chain = QUESTION_JSON_PROMPT_TEMPLATE2 | llm_qwen2_32B | SimpleJsonOutputParser()
# resp = chain.invoke({"question": "人工智能是什么？"})
# print(resp)
#返回直接是一个DICT类型

#四、工具调用
#通常用于智能体调用工具的结果解析
class QuestionsFormatter(BaseModel):
    answer : str = Field(description="对用户问题的回答")
    followup : str = Field(description="用户是否需要继续提问")

runnable = llm_qwen2_32B.bind_tools([QuestionsFormatter]) #除了可以绑定工具，还能绑定type
resp = runnable.invoke("人工智能是什么？")
print(resp.tool_calls[-1]['args'])
