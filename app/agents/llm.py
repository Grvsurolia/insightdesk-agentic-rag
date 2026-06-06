import os

from langchain_openai import ChatOpenAI

MOCK_LLM = os.getenv("MOCK_LLM", "true").lower() == "true"

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# from langchain_ollama import ChatOllama

# llm = ChatOllama(
#     model="llama3.1"
# )