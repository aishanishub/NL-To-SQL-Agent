#token_usage.py
#Extracts token usage information from different types of LLM response objects.
# result: The response object from an LLM call or a Semantic Kernel invocation.
def extract_token_usage(result):
    try:

        if hasattr(result, 'metadata'):
            usage_data = result.metadata.get("usage", {})
            return {
                "prompt_tokens": usage_data.get("prompt_tokens", 0),
                "completion_tokens": usage_data.get("completion_tokens", 0),
                "total_tokens": usage_data.get("total_tokens", 0),
            }

        elif hasattr(result, 'model_dump'):
            dumped = result.model_dump()
            print(" Dumped model from result:", dumped) 
            usage_data = dumped.get("metadata", {}).get("usage", {})
            return {
                "prompt_tokens": usage_data.get("prompt_tokens", 0),
                "completion_tokens": usage_data.get("completion_tokens", 0),
                "total_tokens": usage_data.get("total_tokens", 0),
            }

        print(" No known token usage structure found.")
        return {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

    except Exception as e:
        print(f"Token usage extraction failed: {e}")
        return {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}