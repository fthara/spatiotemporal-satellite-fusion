from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Spatiotemporal Satellite Fusion API", version="0.1.0")


class FusionRequest(BaseModel):
    aoi_geojson: dict
    target_date: str
    index: str = "NDVI"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/v1/fuse")
def trigger_fusion(req: FusionRequest):
    # Placeholder for STAC ingestion orchestration + fusion
    return {
        "status": "queued",
        "target_date": req.target_date,
        "index": req.index,
    }