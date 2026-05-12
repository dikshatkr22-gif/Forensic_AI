from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from forensic_engine import ForensicEngine
import os

app = FastAPI()
engine = ForensicEngine()

# Ensure folders exist
for folder in ["static", "evidence_vault"]:
    if not os.path.exists(folder): os.makedirs(folder)

# Mount frontend
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/analyze")
async def analyze(query: str):
    # Get images from vault
    images = [os.path.join("evidence_vault", f) for f in os.listdir("evidence_vault") 
              if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    if not images:
        return {"error": "No images found in /evidence_vault"}

    raw_results = engine.search_evidence(query, images)

    # Unit VI: Responsible AI / Governance Logic
    # We filter out low-confidence matches to prevent false accusations
    final_findings = []
    for res in raw_results:
        # 0.25 is a standard threshold for CLIP similarity
        status = "CRITICAL_MATCH" if res['score'] > 0.28 else "LOW_CONFIDENCE"
        final_findings.append({**res, "status": status})

    return {"query": query, "findings": final_findings}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)