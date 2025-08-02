#utils/splitter.py
import json
from openai import AzureOpenAI
from typing import Tuple, List, Dict
from config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION
)

# Load ER schema
def load_schema():
    with open("schema/er_schema.json", "r") as f:
        return json.load(f)

# Format schema into a readable string for prompt
def format_schema_prompt(schema_dict):
    prompt_lines = ["Database schema:"]
    for table in schema_dict.get("tables", []):
        cols = ", ".join(field["name"] for field in table.get("fields", []))
        prompt_lines.append(f"- insurance_schema.{table.get('name', '')}({cols})")
    return "\n".join(prompt_lines)

schema = load_schema()
schema_prompt = format_schema_prompt(schema)

# Azure OpenAI Client
client = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
)

# Updated: Split a complex NL query into subqueries (improved LLM prompt)
def split_nl_query(nl_query: str, context_summary: str = "") -> Tuple[List[str], Dict[str, int]]:
    split_prompt = (
        "You are an intelligent assistant that splits complex insurance-related natural language questions "
        "into simpler sub-queries ONLY if each part can be answered independently.\n"
        "If the original query expresses a single idea with conditions (e.g., 'customers whose payments are successful'), "
        "do NOT split it — treat it as one subquery.\n"
        "Pronouns (like 'his', 'her', 'their') should be interpreted using the subject mentioned earlier in the query.\n"
        "Return ONLY a valid JSON object like this:\n"
        '{\n  "subqueries": ["..."]\n}'
    )

    try:
        system_content = split_prompt
        if context_summary:
            system_content += f"\n\nHere is some prior conversation context: {context_summary}"

        response = client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": system_content},
                {"role": "user", "content": nl_query}
            ],
            temperature=0.2,
            max_tokens=1000
        )
        content = response.choices[0].message.content.strip()
        print(f"Raw LLM response for splitting:\n{content}")

        if content.startswith(""):
            content = content.strip("`").strip()
            if content.startswith("json"):
                content = content[4:].strip()

        parsed = json.loads(content)
        if "subqueries" not in parsed or not isinstance(parsed["subqueries"], list):
            raise ValueError("Invalid format: missing 'subqueries'")
        return parsed["subqueries"], {
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens
        }

    except Exception as e:
        print(f" Failed to split query: {e}")
        return [nl_query], {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

# Convert natural language query to SQL and return token usage
def nl_to_sql(nl_query: str) -> Tuple[str, Dict[str, int]]:
    prompt = (
        "You are an AI assistant converting insurance-related natural language questions into SQL queries.\n"
        f"{schema_prompt}\n\n"
        "Use ONLY the tables and columns listed above.\n"
        "Do NOT invent tables or columns. Always use fully qualified table names with schema prefix 'insurance_schema'.\n"
        "Use standard SQL syntax compatible with DuckDB. Do NOT use 'LIMIT'. Use 'TOP' or 'OFFSET FETCH' for limiting rows.\n"
        f"Generate SQL for: {nl_query}"
    )

    try:
        response = client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": "You are a helpful assistant that converts natural language into SQL."},
                {"role": "user", "content": prompt}
            ],
            temperature=0,
            max_tokens=500
        )
        return response.choices[0].message.content.strip(), {
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens
        }
    except Exception as e:
        print(f" Failed to convert to SQL: {e}")
        return "", {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

