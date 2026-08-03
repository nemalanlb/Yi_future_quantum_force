from fastapi import FastAPI

app = FastAPI(title="Unified Urban Infrastructure AI Engine")


@app.get("/health")
def health():
    return {"status": "ok", "service": "ai-engine"}


# TODO: /forecast/demand, /recommend/energy, /detect/anomaly,
# /predict/compliance endpoints go here.
