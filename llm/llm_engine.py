from langchain_openai import ChatOpenAI
from config import LLM_MODEL, OPENAI_API_KEY


def get_llm():
    return ChatOpenAI(
        model=LLM_MODEL,
        temperature=0,
        openai_api_key=OPENAI_API_KEY  # ✅ Explicitly passed
    )
