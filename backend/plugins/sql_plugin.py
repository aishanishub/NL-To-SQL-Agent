#plugins/sql_plugin.py
import semantic_kernel as sk
from semantic_kernel.functions import kernel_function
from policies_db import fetch_data

class SQLPlugin:
    @kernel_function(name="run_sql_query", description="Execute SQL query on insurance database")
    def run_sql_query(self, query: str) -> str:
        results = fetch_data(query)
        if not results:
            return "No results found."
        lines = [", ".join(f"{k}: {v}" for k, v in row.items()) for row in results]
        return "\n".join(lines)