from langchain_openai import ChatOpenAI
from config.settings import OPENAI_API_KEY

# Initialize the LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",  # You can use "gpt-4" if you want
    temperature=0.7,
    api_key=OPENAI_API_KEY
)
