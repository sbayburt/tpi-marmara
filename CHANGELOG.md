# Changelog

## v1.3.0 — December 2026 (revision of the paper)
- `scripts/config.py`: the Overpass filters and the bounding box are now those that produced the published layers
  (tourism=hotel, natural=beach, amenity=restaurant, leisure=marina, tourism=camp_site|caravan_site, tourism=museum,
  amenity=ferry_terminal; bbox 39.8, 26.0, 41.5, 30.5). v1.2.1 listed broader filters (cafés, guest houses, historic=*) and a wider box
  that were not used. `MIN_TPI_CELLS` is 1, which keeps the 128 district units of the paper (v1.2.1 used 20).
- `scripts/01_download_osm.py`: one or more selectors per layer as a list; timeout 900 s; polygon features are represented by the centre
  point returned by `out center`.
- `environment.yml`, `requirements.txt`: the versions with which the results were produced (Python 3.14.2).
- `protected_areas/` (new): verified protected-area inventory, comparison with official records and Table 9 by union and by regime;
  the OpenStreetMap export of 18 October 2026 is archived in `data/protected_areas/`.
- `figures/revision/` (new): scripts of the redrawn Figs. 1, 5, 6 and 10 and of the corrections to Fig. 3; panel (a) of Fig. 1 uses
  the province file of Türkiye from simplemaps.com (CC BY 4.0), included in `figures/revision/data/tr_shp/`.
- `docs/data_sources.md`, `exposure/README.md`: layer names, tags and retrieval dates corrected; the protected-area query documented
  as it was run.
- `README.md`: indicator label (restaurants) and pre-processing step (centre points) corrected; structure and revision section
  added; a repeated section removed.

## v1.2.1 — October 2026
- Code of the submitted version: index pipeline (`scripts/`) and environmental exposure analysis (`exposure/`).
