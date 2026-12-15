from langchain.agents import create_agent

from leishen_04_langchain.core.model import chat_model


def send_email(to: str, subject: str, body: str):
    """发送邮件"""
    email = {"to": to, "subject": subject, "body": body}
    # ... 发送邮件的逻辑

    # 返回发送结果
    return f"Email sent to {to}"


agent = create_agent(
    model=chat_model,
    tools=[send_email],
    system_prompt="你是一个邮件助手，总是使用 send_email 工具发送邮件。",
)
