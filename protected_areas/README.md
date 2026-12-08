# Protected-area inventory (revised paper: Section 3.1, Table 9, Online Resources 2 and 3)

The scripts rebuild the verified inventory of protected areas from the archived OpenStreetMap export, compare it with the official
records and compute Table 9.

| File | Content |
|---|---|
| `../data/protected_areas/osm_protected_areas_20261018.geojson` | OpenStreetMap export of 18 October 2026 (overpass turbo; 122 polygons and 24 untagged member ways). © OpenStreetMap contributors, ODbL |
| `official_records.py` | official records used for the verification: protected-area lists of the provincial environmental status reports of the eleven provinces (2024–2025), legal acts, national totals; every entry names its source |
| `pa_rasterise.py` | step 1: rasterises every polygon on the 250 m grid (cell centre in polygon, even–odd rule) and records its statistics |
| `pa_inventory.py` | step 2: classifies every record (retained or excluded, legal category), joins the official records, computes Table 9 by union and by regime, the overlaps, the comparison with the official records and the sensitivity variants |
| `paths.py` | input and output paths; every path can be overridden with an environment variable |
| `../results/protected_areas/` | the outputs as published: `pa_inventory.csv` (= Online Resource 3, sheet Inventory), `official_comparison.csv`, `pa_metrics_rev7.json`, `pa_inventory_log.txt` |

Inputs besides the export: the TPI surface (`outputs/TPI_kara2.tif`), the district raster written by `exposure/districts.py`, the
distance-to-coast layer of the data record, and the WDPA October 2026 shapefile of Türkiye (for the two Ramsar polygons).

```
python protected_areas/pa_rasterise.py
python protected_areas/pa_inventory.py
```
