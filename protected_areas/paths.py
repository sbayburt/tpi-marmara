"""Paths of the protected-area scripts. Defaults follow the repository layout; every path can be overridden."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "exposure"))           # geo.py, shp.py, proj.py
TPI_RASTER = os.environ.get("TPI_RASTER", os.path.join(ROOT, "outputs", "TPI_kara2.tif"))
DIST_TO_COAST = os.environ.get("TPI_DIST_TO_COAST", os.path.join(ROOT, "outputs", "dist_to_coast_m_250m.tif"))   # Zenodo data record
DISTRICTS_NPZ = os.environ.get("TPI_DISTRICTS_NPZ", os.path.join(ROOT, "outputs", "exposure", "districts.npz"))     # exposure/districts.py
WDPA_DIR = os.environ.get("TPI_WDPA_DIR", os.path.join(ROOT, "data", "exposure_raw", "wdpa"))                      # unzipped WDPA_*_TUR_shp_0/1/2
OSM_EXPORT = os.environ.get("TPI_PA_EXPORT", os.path.join(ROOT, "data", "protected_areas", "osm_protected_areas_20261018.geojson"))
OUT = os.environ.get("TPI_PA_OUT", os.path.join(ROOT, "outputs", "protected_areas"))
os.makedirs(OUT, exist_ok=True)
