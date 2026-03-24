from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import requests
import os

app = FastAPI()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")

# Serve UI static files (local dev only — skipped in Kubernetes where UI runs as separate nginx container)
UI_DIR = os.getenv("UI_DIR", os.path.join(os.path.dirname(__file__), "../ui"))

if os.path.isdir(UI_DIR):
    @app.get("/")
    async def serve_index():
        return FileResponse(os.path.join(UI_DIR, "index.html"))

    app.mount("/static", StaticFiles(directory=UI_DIR), name="static")

    @app.get("/app.js")
    async def serve_js():
        return FileResponse(os.path.join(UI_DIR, "app.js"))

@app.post("/analyze")
async def analyze_log(request: Request):
    data = await request.json()
    log = data.get("log", "")

    # Send log to Ollama LLM
    import json as json_lib
    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={"model": "llama3.2", "prompt": f"Analyze this Kubernetes log and suggest a fix:\n{log}", "stream": False},
        timeout=120
    )

    result = response.json()
    return {"explanation": result.get("response", "No response from LLM"), "fix": "Suggested fix based on log"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
