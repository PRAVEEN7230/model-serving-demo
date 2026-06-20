# Model-Serving Demo — Praveen Suthar

Minimal model-serving demo to demonstrate model deployment & ML infrastructure skills.

What this repo contains

- A small FastAPI app that exposes:
  - `GET /health` — health check
  - `POST /predict` — inference endpoint (JSON input)
  - `GET /metrics` — simple latency counter (demo)
- Dockerfile to containerize the app
- requirements.txt with minimal deps (FastAPI + Uvicorn). Optionally add `transformers` or speech libs.
- tests/ with a basic pytest for /health and /predict

Why this helps your application

- Provides a tangible artifact for your CV: "Model-serving demo: Dockerized inference API with basic observability and latency metrics."  
- Shows end-to-end deployment readiness: container, API, test, README with run instructions.

Quick start (local)

1. Create a virtualenv and install deps:

   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

2. Run locally:

   uvicorn app.main:app --host 0.0.0.0 --port 8080

3. Health check:

   curl http://localhost:8080/health

4. Predict example:

   curl -s -H "Content-Type: application/json" -d '{"inputs": "hello world"}' http://localhost:8080/predict | jq

Docker (build & run)

  docker build -t model-serving-demo .
  docker run -p 8080:8080 model-serving-demo

Notes

- The current /predict is a lightweight placeholder (returns a simple transformed response). Replace internal `predict()` logic with a real model (Hugging Face, speech model, or a small RL policy) when ready. See `app/main.py` comments for guidance.
- To demonstrate ML infra: add a simple CI workflow, Prometheus exporter, or deploy to a small cloud instance; record latency delta in the CV bullet when done.
