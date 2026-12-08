# Figures of the revised paper (Figs. 1, 3, 5, 6 and 10)

All maps share one cartographic base (`mapbase.py`): the analysis grid (WGS 84 / UTM zone 35N, EPSG:32635, 250 m), the same land and
sea tones, province and district-unit boundaries, a graticule in geographic coordinates, a north arrow and a segmented scale bar.
numpy, scipy, matplotlib and tifffile only; fonts: Liberation Sans.

| Script | Figure | Needs |
|---|---|---|
| `fig1.py` | Fig. 1 study area | inputs below; panel (a): `data/tr_shp/` |
| `fig3_patch.py` | Fig. 3: corrects the indicator box, a legend label and the class limits of the ArcMap export | the ArcMap export (`TPI_FIG3_SOURCE`) |
| `fig5.py` | Fig. 5 Gi* classes and high-pressure cells | district units with the final `GiClass` field |
| `scenarios.py`, `fig6.py` | Fig. 6 weighting scenarios | the eight `*_kde.tif` density rasters |
| `fig10.py` | Fig. 10 exposure | outputs of `exposure/` and `protected_areas/` |

Inputs (`TPI_INPUT_DIR`, default `data/inputs/`): `TPI_kara2.tif`, `Il_polygon.*` (provinces), `TPI_ANALIZ_SONUC.*` (128 district units
with results), the `*_kde.tif` density rasters; plus `derived.npz`, `districts.npz`, `cells.npz` and `metrics.json` written by
`exposure/` (`TPI_OUT_DIR`) and `pa_rings_rev7.pkl` written by `protected_areas/pa_inventory.py` (`TPI_PA_OUT`). The province layer
`Il_polygon` attaches Samothrace to Çanakkale; `mapbase.py` leaves it out.

Panel (a) of Fig. 1 draws the 81 provinces of Türkiye from the simplemaps.com country file in `data/tr_shp/` (`tr.shp`, WGS 84,
projected to the Albers equal-area conic of the province layer); released under CC BY 4.0, licence in `data/tr_shp/license_gis.txt`.
