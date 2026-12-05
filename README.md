A deterministic spatiotemporal data fusion engine and crash-safe chunked binary raster store that reconstructs daily 10m spectral indices (**NDVI** and **NDWI**) from sparse 10m observations and daily 250m coarse observations.

## Core Architecture

1. **Regularized Inverse-Problem Fusion Solver (Matrix-Free PCG):**
   - Formulates daily 10m reconstruction as a sparse regularized least-squares problem:
     $$\min_{x_t} \|H x_t - y_t\|_2^2 + \lambda_{\text{temp}} \|W_t (x_t - x_{\text{prior}})\|_2^2 + \lambda_{\text{spat}} \|\nabla x_t\|_2^2$$
   - Models the exact area-weighted spatial aggregation operator $H$ (with 1-pixel misregistration estimation), adapts temporal regularization weights $W_t$ during abrupt harvest/flood events, and solves via a custom Preconditioned Conjugate Gradient (PCG) solver.
   - Benchmarked head-to-head against a vectorized STARFM baseline on held-out ground truth, reporting error separately on **stable** vs. **changed** pixels and enforcing coarse radiometric consistency.

2. **Crash-Safe Chunked Spatiotemporal Raster Store:**
   - Custom binary format partitioning $(T, Y, X)$ cubes into fixed 3D spatial-temporal chunks with scale-factor `int16` quantization and `zlib` compression.
   - Append-only chunk writes with a CRC32-verified byte-offset index committed atomically via `os.replace`, guaranteeing readability after mid-write crashes.

3. **Synthetic Benchmark World Generator:**
   - Generates a $1024 \times 1024$ (10m) $\times 180$-day ground-truth landscape with procedural land parcels, seasonal phenology, abrupt harvest/flood step changes, cloud/shadow masks, and sensor misregistration.

## Quickstart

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
