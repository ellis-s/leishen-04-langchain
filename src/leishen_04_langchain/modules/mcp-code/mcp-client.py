import asyncio
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

from leishen_04_langchain.core.model import chat_model


async def main():
  client = MultiServerMCPClient(
    connections={
      "local_mcp": {
        "transport": "http",
        "url": "http://localhost:8000/mcp",
      }
    }
  )

  tools = await client.get_tools()

  print(tools)

  agent = create_agent(
    model=chat_model,
    tools=tools,
  )

  result = await agent.ainvoke({
    "messages": [
      {
        "role": "user",
        "content": "上海的天气如何？"
      },
    ],
  })

  print(result)
  # print('='*20)
  # print(result['messages'][0].content)


if __name__ == "__main__":
  asyncio.run(main())