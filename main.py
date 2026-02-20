import os

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_openai import AzureChatOpenAI


load_dotenv()


def main():
    information = """Elon Reeve Musk (/ˈiːlɒn/ EE-lon; born June 28, 1971) is a businessman and entrepreneur known for his leadership of Tesla, SpaceX, Twitter, and xAI. Musk has been the wealthiest person in the world since 2025; as of February 2026, Forbes estimates his net worth to be around US$852 billion.

Born into a wealthy family in Pretoria, South Africa, Musk emigrated in 1989 to Canada; he has Canadian citizenship since his mother was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California to pursue business ventures. In 1995, Musk co-founded the software company Zip2."""
   
    summary_template = """
given the information {information} about a person i want you to create:
1. A short summary
2. two interesting facts about them
"""
    summary_prompt_template = PromptTemplate(
       input_variables=["information"],template=summary_template
   )
    llm = AzureChatOpenAI(
    azure_deployment="gpt-5-nano",  # or your deployment
    api_version="2024-12-01-preview",  # or your api version
    temperature=1,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    # other params...
)
    chain =summary_prompt_template | llm
    response=chain.invoke(input={"information":information})   
    print(response.content)  
if __name__ == "__main__":
    main()
