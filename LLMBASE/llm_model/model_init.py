from langchain_openai import ChatOpenAI

from env.env_utils import OPENAI_API_KEY, MODEL_NAME, MODEL_BASE_URL

#适用OpenAI
# client = OpenAI(base_url="http://10.72.1.55:6666/v1", api_key="xxxx")
#
#
# resp = client.chat.completions.create(
#     model = "Qwen2.5-32B-Instruct-AWQ_main",
#     messages = [{'role':'user', 'content':'hello'}],
#     temperature=0.8,
#     #惩罚已经出现过的主题或实体，鼓励模型引入新的概念，减少内容中重复讨论同一事物的情况。
#     presence_penalty = 1.5,
#
#     #qwen3特有的参数，enable_thinking ,表示是否开启深度思考
#     extra_body = {'chat_template_kwargs':{'enable_thinking':True}}
# )
#
# print(resp.choices[0].message.content)


#更通用的模型调用调用库，几乎支持所有的模型：
llm_qwen2_32B = ChatOpenAI(
    model =  MODEL_NAME,
    base_url=MODEL_BASE_URL,
    api_key = OPENAI_API_KEY,
    temperature=0.8
)