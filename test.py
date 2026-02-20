from langchain_openai import AzureChatOpenAI
from langchain_core.messages import HumanMessage
import os
from dotenv import load_dotenv

load_dotenv()

llm = AzureChatOpenAI(
    azure_deployment="gpt-5-nano",  # or your deployment
    api_version="2024-12-01-preview",  # or your api version
    temperature=1,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    # other params...
)
response = llm.invoke("what is the capital of france")
print(response.content)