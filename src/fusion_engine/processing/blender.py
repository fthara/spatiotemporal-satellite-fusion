import xarray as xr
import numpy as np


def compute_ndvi(nir: xr.DataArray, red: xr.DataArray) -> xr.DataArray:
    """Calculates NDVI while avoiding division by zero."""
    denom = nir + red
    ndvi = xr.where(denom != 0, (nir - red) / denom, np.nan)
    return ndvi.clip(-1.0, 1.0)


def fuse_temporal_delta(
    sentinel_base: xr.DataArray,
    modis_t0: xr.DataArray,
    modis_t1: xr.DataArray,
) -> xr.DataArray:
    """
    Spatiotemporal fusion based on temporal variation (Delta-based Downscaling).
    
    Args:
        sentinel_base: Index (e.g., NDVI) at 10m resolution on the base date t0.
        modis_t0: MODIS index already resampled to the 10m grid at date t0.
        modis_t1: MODIS index already resampled to the 10m grid for the target date t1.
    Returns:
        Synthetic DataArray at 10m estimated for date t1.
    """
    temporal_delta = modis_t1 - modis_t0
    fused = sentinel_base + temporal_delta
    return fused.clip(-1.0, 1.0)