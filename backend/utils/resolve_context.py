#utils/resolve_context.py
from config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION,
)
from openai import AzureOpenAI

client = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
)
#Use Azure OpenAI to resolve pronouns in the current query using past queries.Returns resolved query and token usage.
def resolve_user_query(user_query: str, history: list[str]) -> tuple[str, dict]: #user_query - current, histroy - past queries
    
    system_prompt = (
        "You are a helpful assistant resolving pronouns and references in natural language questions.\n"
        "You will receive a list of prior user questions and the current question.\n"
        "Your job is to rewrite the current query by replacing vague pronouns like 'her', 'his', 'their', etc., "
        "with the correct named entity from the previous queries. Return only the rewritten query."
    )
    # Construct the messages list for the chat completion API.
    messages = [{"role": "system", "content": system_prompt}]
    for past in history:
        messages.append({"role": "user", "content": past}) #building a list of the past queries
    messages.append({"role": "user", "content": user_query}) #adding the current query

    completion = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=messages,
    )

    resolved = completion.choices[0].message.content.strip()
    usage = completion.usage.model_dump() if completion.usage else { #model_dump() is for the token usage retrieval
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_tokens": 0
    }

    return resolved, usage