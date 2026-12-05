import numpy as np
import xarray as xr
from fusion_engine.processing.blender import compute_ndvi, fuse_temporal_delta


def test_fuse_temporal_delta_preserves_spatial_detail():
    # Grade 2x2 representando alta resolução (Sentinel 10m)
    s2_t0 = xr.DataArray(
        np.array([[0.70, 0.80], [0.50, 0.60]]),
        dims=["y", "x"],
    )
    # MODIS reamostrado (uniforme no bloco) teve queda de -0.05 entre t0 e t1
    modis_t0 = xr.DataArray(np.full((2, 2), 0.65), dims=["y", "x"])
    modis_t1 = xr.DataArray(np.full((2, 2), 0.60), dims=["y", "x"])

    result = fuse_temporal_delta(s2_t0, modis_t0, modis_t1)

    expected = np.array([[0.65, 0.75], [0.45, 0.55]])
    np.testing.assert_allclose(result.values, expected, rtol=1e-5)