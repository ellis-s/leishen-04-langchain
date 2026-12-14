import asyncio
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

from leishen_04_langchain.core.model import chat_model


async def main():
  client = MultiServerMCPClient(
    connections={
      "local_mcp": {
        "transport": "http",
        "url": "https://mcp.tavily.com/mcp/?tavilyApiKey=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",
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
        "content": "查询英伟达最新股价"
      },
    ],
  })

  print(result)
  # print('='*20)
  # print(result['messages'][0].content)


if __name__ == "__main__":
  asyncio.run(main())