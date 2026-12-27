import os
from functools import lru_cache
from langchain.chat_models import init_chat_model
from llm.api_key import get_api_key

PROVIDERS={"openai": "openai", "groq": "groq", "gemini": "google_genai"}

@lru_cache(maxsize=1)
def get_llm():
    provider=os.environ["LLM_PROVIDER"]
    model=os.environ['LLM_MODEL']
    return init_chat_model(
        model,
        model_provider=PROVIDERS[provider],
        api_key=get_api_key(provider=provider),
        temperature=0
    )