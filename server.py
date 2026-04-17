from fastapi import FastAPI
import asyncio
from orchestrator import orchestration

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "FastAPI is running"}

@app.get("/run-orchestration")
async def run_orchestration():
    result = await orchestration()
    return {"result": result}