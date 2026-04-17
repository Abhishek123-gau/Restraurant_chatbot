from fastapi import FastAPI
from pydantic import BaseModel
import asyncio
from orchestrator import orchestration, memory
from llm import model_output
from tools import cancel_order, send_mail

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class ChatRequest(BaseModel):
    query: str

@app.get("/")
async def root():
    return {"message": "FastAPI is running"}

@app.get("/run-orchestration")
async def run_orchestration():
    # This still hangs waiting for input in console, kept for compatibility
    result = await orchestration()
    return {"result": result}

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    query = request.query
    llm_output = model_output(query, memory)
    
    # Update memory
    memory.append({'role': 'user', 'content': query})
    memory.append({'role': 'assistant', 'content': str(llm_output)})

    responses = [f"LLM Output: {llm_output}"]

    # Order processing
    if llm_output.order_id is not None:
        responses.append("Cancelling order...")
        res = await cancel_order(llm_output.order_id)
        responses.append(f"Order cancel status: {res['status']} ({res.get('reason','')})")
        memory.append({'role': 'assistant', 'content': f"Order cancelled: {llm_output.order_id}"})
    else:
        responses.append("Please provide the order_id.")
        memory.append({'role': 'assistant', 'content': "Please provide the order_id."})

    # Email processing
    if llm_output.email_id is None:
        responses.append("Please provide a valid email_id")
        memory.append({'role': 'assistant', 'content': "Please provide a valid email_id"})
    else:
        try:
            res = await send_mail(llm_output.email_id)
            responses.append(f"Mail status: {res['status']} ({res.get('reason','')})")
        except Exception as e:
            responses.append(f"Error sending mail: {e}")

    return {
        "output": "\n".join(responses),
        "llm_parsed": llm_output.model_dump()
    }