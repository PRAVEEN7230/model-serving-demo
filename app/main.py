from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time
import statistics

app = FastAPI(title="Model Serving Demo")

class PredictRequest(BaseModel):
    inputs: str

# Simple in-memory metrics
latencies = []

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/metrics")
async def metrics():
    # Basic metrics for demo purposes
    return {
        "requests_count": len(latencies),
        "p50_latency_ms": statistics.median(latencies) if latencies else 0,
        "p95_latency_ms": (sorted(latencies)[int(len(latencies)*0.95)] if latencies else 0)
    }

@app.post("/predict")
async def predict(req: PredictRequest):
    """
    Demo predict endpoint.

    Replace the body of `model_infer` with calls to a real model (transformers, speech model, or a lightweight torch/tf model).
    Keep the API signature stable so this demo can be cited in the CV as a model-serving endpoint.
    """
    start = time.time()
    try:
        out = model_infer(req.inputs)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    latency = (time.time() - start) * 1000.0
    latencies.append(latency)
    return {"result": out, "latency_ms": round(latency, 1)}


def model_infer(text: str) -> dict:
    """
    Placeholder inference function.

    To replace with a real model:
    - Option A (text): load a small HF model and tokenizer and run inference.
    - Option B (speech): call a local model or external API that performs speech->text or speech inference.

    Keep response small and JSON-serializable.
    """
    # Simple deterministic demo: return token counts and reversed text
    tokens = text.strip().split()
    return {"tokens": len(tokens), "reversed": " ".join(reversed(tokens))}
