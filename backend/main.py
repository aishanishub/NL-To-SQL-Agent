#main.py
import asyncio
import re
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
from semantic_kernel.functions.kernel_arguments import KernelArguments
from config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION
)
from plugins.sql_plugin import SQLPlugin
from utils import splitter
from utils.resolve_context import resolve_user_query 
from token_usage import extract_token_usage
from openai import AzureOpenAI  

# Initialize Semantic Kernel
kernel = Kernel()
kernel.add_service(
    AzureChatCompletion(
        service_id="azure_openai",
        deployment_name=AZURE_OPENAI_DEPLOYMENT,
        endpoint=AZURE_OPENAI_ENDPOINT,
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION,
    )
)

# Load the SQL plugin
kernel.add_plugin(SQLPlugin(), plugin_name="sql")

# Initialize AzureOpenAI client
client = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
)

# Track prior user queries for context
conversation_context = {
    "history": []
}

# Clean SQL blocks wrapped in markdown
def clean_sql(sql: str) -> str:
    # Match and extract SQL code inside ```sql ... ``` or ``` ... ``` blocks
    match = re.search(r"```(?:sql)?\s*(.*?)\s*```", sql, re.DOTALL | re.IGNORECASE)
    if match:
        sql = match.group(1)
    return sql.strip().replace("insurance_schema.", "")  # Remove schema for DuckDB

# Main function block
async def process_query(user_query: str):
    print(f"\n User query: {user_query}")

    resolved_query, resolve_tokens = resolve_user_query(user_query, conversation_context["history"])
    print(f" Resolved query: {resolved_query}")

    conversation_context["history"].append(user_query)

    subqueries, split_tokens = splitter.split_nl_query(resolved_query)
    print(f" Subqueries identified: {subqueries}")

    final_results = []
    total_prompt = split_tokens["prompt_tokens"] + resolve_tokens["prompt_tokens"]
    total_completion = split_tokens["completion_tokens"] + resolve_tokens["completion_tokens"]
    total_tokens = split_tokens["total_tokens"] + resolve_tokens["total_tokens"]

    for i, subquery in enumerate(subqueries, 1):
        print(f"\n Processing subquery {i}: {subquery}")

        raw_sql, sql_tokens = splitter.nl_to_sql(subquery)
        sql_query = clean_sql(raw_sql)
        print(f" Generated SQL: {sql_query}")

        total_prompt += sql_tokens["prompt_tokens"]
        total_completion += sql_tokens["completion_tokens"]
        total_tokens += sql_tokens["total_tokens"]

        if not sql_query.lower().startswith("select"):
            print(f" Invalid SQL generated for subquery: {subquery}")
            final_results.append(f" Invalid SQL generated for subquery: {subquery}")
            continue

        args = KernelArguments(query=sql_query)
        result = await kernel.invoke(
            plugin_name="sql",
            function_name="run_sql_query",
            arguments=args
        )
        result_text = str(result).strip()
        final_results.append(f" Results for '{subquery}':\n{result_text}")

        usage = extract_token_usage(result)
        total_prompt += usage["prompt_tokens"]
        total_completion += usage["completion_tokens"]
        total_tokens += usage["total_tokens"]

    prompt_for_llm = (
        "Summarize the following SQL query results into a clear, human-readable paragraph:\n\n"
        + "\n".join(final_results)
    )

    loop = asyncio.get_running_loop()
    response = await loop.run_in_executor(
        None,
        lambda: client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt_for_llm}
            ],
            temperature=0.2,
            max_tokens=500,
        ),
    )

    summary_text = (response.choices[0].message.content or "").strip()
    print("\nFinal Answer:")
    print("\n".join(final_results))

    print("\nAnswer:")
    print(summary_text)

    usage = response.usage
    total_prompt += usage.prompt_tokens
    total_completion += usage.completion_tokens
    total_tokens += usage.total_tokens

    print("\nTotal Token Usage:")
    print(f" Prompt Tokens: {total_prompt}")
    print(f" Completion Tokens: {total_completion}")
    print(f" Total Tokens: {total_tokens}")

async def main():
    print(" Insurance NL-to-SQL Agent\n")

    while True:
        user_input = input("\n Enter your insurance-related question (or 'exit'): ").strip()
        if user_input.lower() == "exit":
            print(" Exiting agent.")
            break
        await process_query(user_input)

if __name__ == "__main__":
    asyncio.run(main())