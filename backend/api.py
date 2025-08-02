#api.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import asyncio
from main import process_query
import contextlib
import io

app = FastAPI()

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this to specific domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input format expected from frontend
class QueryRequest(BaseModel):
    query: str

# Output format to frontend
class ChatMessage(BaseModel):
    role: str  # 'user' or 'system'
    content: str

@app.post("/chat", response_model=list[ChatMessage])
async def chat_endpoint(payload: QueryRequest):
    user_query = payload.query.strip()
    print(f"\n[✓] Received user query: {user_query}")

    # Only system response will be returned to frontend
    f = io.StringIO()
    try:
        with contextlib.redirect_stdout(f):
            await process_query(user_query)
    except Exception as e:
        print(f"[!] Exception during query processing: {e}")
        return [ChatMessage(role="system", content=f"❌ Error: {str(e)}")]

    raw_output = f.getvalue().strip()
    print(f"[✓] Captured output:\n{raw_output}")

    # Extract only "Generated SQL" and "Answer"
    lines = raw_output.splitlines()
    filtered_lines = []
    capture_sql = False

    for i, line in enumerate(lines):
        if line.strip().startswith("Generated SQL:"):
            capture_sql = True
            filtered_lines.append(line)
        elif capture_sql and not line.strip():
            capture_sql = False  # stop capturing on empty line
        elif capture_sql:
            filtered_lines.append(line)

        if line.strip().startswith("Answer:"):
            filtered_lines.append(line)
            if i + 1 < len(lines):
                filtered_lines.append(lines[i + 1])  # include actual answer
            break

    system_output = "\n".join(filtered_lines).strip()
    if not system_output:
        system_output = "⚠ No response received from agent."

    final_message = ChatMessage(role="system", content=system_output)
    print(f"[✓] Final message returned:\n{final_message}")
    
    return [final_message]