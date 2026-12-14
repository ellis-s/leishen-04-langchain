

import os
from langchain_openai.chat_models.base import ChatOpenAI


chat_model = ChatOpenAI(
  base_url='https://dashscope.aliyuncs.com/compatible-mode/v1',
  api_key=os.getenv("DASHSCOPE_API_KEY"),
  model="qwen4-max",
  temperature=0.7
)