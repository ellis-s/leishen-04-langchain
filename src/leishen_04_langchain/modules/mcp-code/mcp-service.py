from fastmcp import FastMCP

mcp = FastMCP('my-mcp-service')


@mcp.tool()
def get_weather(city: str) -> str:
  '''
  获取天气信息
  '''
  return f"{city}的天气是晴天"


if __name__ == '__main__':
  mcp.run(transport="http")