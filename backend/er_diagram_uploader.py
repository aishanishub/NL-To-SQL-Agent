#er_diagram_uploader.py
#to interact with Azure Open AI service (here - GPT-4o for the vision capabilities)
import base64
import json
import os
import re
from pathlib import Path

from openai import AzureOpenAI
from config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION
)

# Initialize Azure OpenAI client
client = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
)

def encode_file_to_base64(file_path: str) -> str: #encoding into a base64 string to be sent to gpt-4o vision
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def clean_markdown_json(text: str) -> str:
    # Remove ```json ... ``` blocks and other ``` blocks to extract raw JSON
    cleaned = re.sub(r"```json\s*([\s\S]*?)```", r"\1", text, flags=re.IGNORECASE)
    cleaned = re.sub(r"```([\s\S]*?)```", r"\1", cleaned)
    return cleaned.strip()
#extracts the information from the ER diagram and stores it as a JSON file
def extract_er_schema_from_image(file_path: str, output_path: str = "er_schema.json") -> dict:
    ext = Path(file_path).suffix.lower()
    if ext not in [".png", ".jpg", ".jpeg", ".pdf"]:
        raise ValueError("Only image or PDF formats are supported.")

    print(f"Encoding ER diagram: {file_path}")
    base64_data = encode_file_to_base64(file_path)

    print("Sending to Azure OpenAI (GPT-4o Vision)...")
    response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert in interpreting database ER diagrams and converting them into JSON schema format "
                    "including table names, field names, data types, primary keys, and foreign keys."
                )
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "Please extract all table names, fields, data types (if visible), and primary/foreign key "
                            "relationships from this ER diagram. Return the response as structured JSON like:\n\n"
                            "{\n  \"tables\": [\n    {\n      \"name\": \"Customers\",\n      \"fields\": [\n        "
                            "{\"name\": \"CustomerID\", \"type\": \"INT\", \"primary_key\": true},\n        "
                            "{\"name\": \"Name\", \"type\": \"VARCHAR\"},\n        ...\n      ],\n      \"foreign_keys\": [\n "
                            "       {\"field\": \"PolicyID\", \"references\": {\"table\": \"Policies\", \"field\": \"PolicyID\"}}\n "
                            "     ]\n    },\n    ...\n  ]\n}"
                        )
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/{ext[1:]};base64,{base64_data}"
                        }
                    }
                ]
            }
        ],
        max_tokens=3000,
        temperature=0.2,
    )

    content = response.choices[0].message.content
    print("Received response from model.")

    try:
        cleaned_content = clean_markdown_json(content)
        schema_data = json.loads(cleaned_content)

        # Ensure the output directory exists
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(schema_data, f, indent=2, ensure_ascii=False)
        print(f" Schema saved to {output_path}")
        return schema_data

    except json.JSONDecodeError:
        print("Failed to parse schema as JSON.")
        print("Model output:\n", content)
        return {}

if __name__ == "__main__":
    input_path = "C:/Users/KIIT/Desktop/projects/nltosql_agent/backend/schema/er_diagram.jpg"
    output_path = "C:/Users/KIIT/Desktop/projects/nltosql_agent/backend/schema/er_schema.json"
    extract_er_schema_from_image(input_path, output_path)