"""Minimal API bootstrap; sync endpoints are intentionally not enabled yet."""
from fastapi import FastAPI

app = FastAPI(title="BreathMap Sync API", version="0.1.0", description="Optional approved-summary synchronisation; not required for on-device inference.")

@app.get("/health", tags=["system"])
def health():
    return {"status": "ok", "service": "breathmap-sync-api"}
