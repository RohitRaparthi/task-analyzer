from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from scoring import analyze
from typing import List, Dict

app = FastAPI(title="Smart Task Analyzer - Pure Python Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/tasks/analyze/")
async def analyze_tasks(tasks: List[Dict], strategy: str = "Smart Balance"):
    result = analyze(tasks, strategy)
    return result

@app.get("/api/tasks/suggest/")
async def suggest_tasks(top: int = 3, strategy: str = "Smart Balance"):
    with open("sample_tasks.json") as f:
        tasks = json.load(f)
    result = analyze(tasks, strategy)
    return {"suggestions": result["results"][:top]}
