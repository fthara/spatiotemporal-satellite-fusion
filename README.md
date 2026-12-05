A deterministic spatiotemporal data fusion engine and REST API designed to synthesize daily, high-spatial-resolution spectral indices (**NDVI** and **NDWI** at 10m resolution) by combining sparse high-resolution observations (Sentinel-2 style) with daily coarse-resolution observations (MODIS style).

## Overview

Earth observation workflows often face a trade-off between **spatial resolution** (e.g., 10m every ~5–8 days) and **temporal revisit frequency** (e.g., 250m–500m daily). This project solves that gap using deterministic, physics-informed map algebra (delta-based spatiotemporal downscaling) rather than heavy black-box machine learning models.

### Key Capabilities
* **Synthetic & Cloud-Native Ingestion:** Generates reproducible multi-sensor raster fixtures and supports partial reading of Cloud Optimized GeoTIFFs (COGs).
* **Automated Cloud Masking:** Bitmask filtering using Sentinel-2 Scene Classification Layer (`SCL`) and MODIS Quality Assessment (`QA`) flags.
* **Spatial Grid Alignment:** Reprojection and spatial resampling (`rioxarray` / `rasterio`) to align multi-resolution grids onto a unified 10m coordinate reference system.
* **Deterministic Fusion Engine:** Computes relative temporal gradients ($\Delta$) from daily coarse observations and applies them to the latest cloud-free high-resolution structural baseline.
* **Zarr Storage & FastAPI Delivery:** Persists synthetic spatiotemporal cubes in **Zarr** format and exposes REST endpoints to query daily interpolated time-series and zonal statistics over GeoJSON polygons.

## Project Structure

```text
spatiotemporal-satellite-fusion/
├── pyproject.toml
├── LICENSE
├── README.md
├── src/
│   └── fusion_engine/
│       ├── config.py              # Default AOI, grid parameters, and spectral band configs
│       ├── ingestion/
│       │   └── stac_client.py     # Multi-sensor data loader & synthetic cube generator
│       ├── processing/
│       │   ├── cloud_mask.py      # SCL / QA cloud and shadow bitmask filtering
│       │   ├── alignment.py       # Reprojection and resampling to 10m target grid
│       │   └── blender.py         # Deterministic delta-based spatiotemporal fusion
│       ├── storage/
│       │   └── zarr_store.py      # Zarr spatiotemporal cube read/write utilities
│       └── api/
│           └── main.py            # FastAPI endpoints for fusion and zonal statistics
└── tests/
    ├── test_blender.py
    └── test_cloud_mask.py
```

## Quick start

```bash
uv venv
source .venv/bin/activate
uv pip install -e ".[dev]"
```

## Running Tests
```bash
pytest
```
## Running the API
```bash
uvicorn fusion_engine.api.main:app --reload
```
## License

This project is licensed under the MIT License — see the LICENSE file for details.
