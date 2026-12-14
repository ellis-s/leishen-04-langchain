

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage

from leishen_04_langchain.core.model import chat_model


agent = create_agent(
  model=chat_model,
)

result = agent.invoke(
 input={
  "messages": [
    HumanMessage(content="What is the meaning of life?")  
  ]
 }
)

print(result['messages'][-1].content)
print('\n\n')
print(result['messages'][-1].usage_metadata)
