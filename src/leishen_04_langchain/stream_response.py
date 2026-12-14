


from langchain.agents import create_agent
from langchain_core.tools import tool

from leishen_04_langchain.core.model import chat_model


@tool
def sum(a: int, b: int) -> int:
  '''
  计算两个整数的和
  '''
  return a + b

@tool
def mul(a: int, b: int) -> int:
  '''
  计算两个整数的乘积
  '''
  return a * b

agent = create_agent(
  model=chat_model,
  tools=[sum, mul],
)

chunks = agent.stream({
  'messages': [
    {
      'role': 'user',
      'content': '计算 1 + 2'
    }
  ],
}, stream_mode="messages")
'''
stream_mode
  默认是 "updates"

  values: 每次返回包含之前的所有 Message
  updates: 每次返回最新的一条完整的 Message
  messages: 每次返回一条实时的 Message，但是内容不一定完整

'''


for chunk in chunks:
    # print(chunk)
    # print('\n\n')
    print(chunk[0].content, end='', flush=True)




