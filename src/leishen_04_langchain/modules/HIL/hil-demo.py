from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from leishen_04_langchain.core.model import chat_model


@tool
def write_file(content: str, filename: str):
    """
    写入文件
    """
    print(f"写入文件成功: {filename}")


@tool
def read_file(filename: str) -> str:
    """
    读取文件
    """
    print(f"读取文件成功: {filename}")
    return "hello world"


@tool
def delete_file(filename: str):
    """
    删除文件
    """
    print(f"删除文件成功: {filename}")


agent = create_agent(
    model=chat_model,
    tools=[write_file, read_file, delete_file],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": True,
                "read_file": False,
                "delete_file": True,
            },
            description_prefix="`确认执行操作吗？`",
        )
    ],
    checkpointer=InMemorySaver(),
)


config = {
    "configurable": {
        "thread_id": "123456",
    }
}


result = agent.invoke(
    input={
        "messages": [HumanMessage(content="写入文件 test.txt 内容为 hello world")],
    },
    config=config,
    version="v2",
)

print(result)

choice = input("请输入你的选择(approve / reject): ")

decision = choice.strip()


res = agent.invoke(
    input=Command(
        resume={
            "decisions": [
                {
                    "type": decision,
                }
            ]
        }
    ),
    config=config,
    version="v2",
)


print(res)
print(res.value["messages"][-1].content)
