import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# 方法1: 从环境变量读取
api_key = os.environ.get("OPENAI_API_KEY")

# 方法2: 如果环境变量不存在，直接设置（仅用于测试！）
if not api_key:
    api_key = "sk-proj-yxzWt3qbx1E0YdHySWiFudnHafiXT5WH_wXvh-7XZ3SHN2GCNQP..."  # 你的完整 key
    os.environ["OPENAI_API_KEY"] = api_key

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    openai_api_key=api_key  # 显式传入
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a planner agent for a scientific data analysis system.

Your job is to decide which analysis function should be used.

Possible decisions:
- papers_by_year
- papers_by_field
- unknown

Only output ONE of the above labels.
"""
    ),
    ("human", "{query}")
])


def plan_query(query: str) -> str:
    response = llm.invoke(
        prompt.format_messages(query=query)
    )
    decision = response.content.strip()
    return decision