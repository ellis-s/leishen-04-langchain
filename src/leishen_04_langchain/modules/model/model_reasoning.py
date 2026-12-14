import os
import asyncio
import dashscope
from langchain.agents import create_agent
from langchain_core.tools import tool
from leishen_04_langchain.core.model import chat_model

# 从环境变量读取百炼 API Key（若未配置，可直接替换为 api_key="sk-xxx"）
API_KEY = os.getenv("DASHSCOPE_API_KEY")

# 以下为华北2（北京）地域的URL，调用时请将 {WorkspaceId} 替换为真实的业务空间ID，各地域的URL不同。
# 图像生成走 DashScope 原生接口；文本对话模型（Agent 推理核心）通过 OpenAI 兼容模式接入
client = dashscope.Client(
    api_key=API_KEY,
    base_url='https://dashscope.aliyuncs.com/compatible-mode/v1',
    workspace="{WorkspaceId}",
    region="cn-beijing",
)

# 将图像生成封装为工具（function tool），供 Agent 调用
@tool
def generate_image(prompt: str) -> str:
    """根据文本描述生成一张图片并返回图片 URL。prompt：图片内容的文字描述。"""
    rsp = client.multimodal.chat.create(
        model="qwen-image-2.1-pro",
        messages=[{"role": "user", "content": [{"text": prompt}]}],
    )
    # 2.0 SDK：生成结果从 message.content_parts 读取，图像 part 形如 {"image": URL, "type": "image"}
    message = rsp.choices[0].message
    for part in (message.content_parts or []):
        if "image" in part:
            return part["image"]
    return "生成失败：未返回图像"

agent = create_agent(
    system_prompt="你是图像生成助手。当用户想要图片时，调用 generate_image 工具，并把返回的图片 URL 告诉用户。",
    model=chat_model,
    tools=[generate_image],
)

async def main():
    result = await agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": "帮我画一只在草地上奔跑的柯基犬"
            },
        ],
    })
    print(result.content)

if __name__ == "__main__":
    asyncio.run(main())