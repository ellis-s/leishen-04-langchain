from dotenv import load_dotenv
from langchain.agents import AgentState, create_agent
from langchain_core.tools import tool
from langchain_openai.chat_models.base import ChatOpenAI
from langgraph.prebuilt.tool_node import ToolRuntime

load_dotenv()

import os

# # 3. 定义模型
chat_model = ChatOpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    model="qwen4-max",
    temperature=0.7,
)


class CustomState(AgentState):
    user_profile: dict


@tool
def get_user_profile(runtime: ToolRuntime[CustomState]):
    """
    获取输入的用户信息
    """
    print(f"runtime.state = {runtime.state}")
    return runtime.state["user_profile"]


agent = create_agent(
    model=chat_model,
    tools=[get_user_profile],
    state_schema=CustomState,
)

result = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "当前用户年龄是多少？"},
        ],
        "user_profile": {
            "name": "张三",
            "age": 30,
        },
        "config": {
            "configurable": {
                "thread_id": "123456",
            }
        },
    }
)

print(result)
